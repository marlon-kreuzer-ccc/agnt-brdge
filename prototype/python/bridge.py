#!/usr/bin/env python3
"""AGNT BRDGE prototype: allowlist-only local-agent runner.

This prototype proves the safety boundary, not the final product:

- binds to loopback by default;
- requires a token for every endpoint except /health;
- runs only command templates from local configuration;
- restricts working directories to approved roots;
- logs every job;
- supports timeout and cancellation;
- has no free shell and no public-internet mode.
"""

from __future__ import annotations

import json
import re
import secrets
import subprocess
import sys
import threading
import time
import uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

DEFAULT_BIND_HOST = "127.0.0.1"
DEFAULT_PORT = 8765
MIN_TOKEN_LENGTH = 24
PLACEHOLDER_RE = re.compile(r"\{([a-zA-Z_][a-zA-Z0-9_]*)\}")


def load_config(path: Path) -> dict[str, Any]:
    if not path.exists():
        raise FileNotFoundError(
            f"{path} does not exist. Copy config.example.json to config.json and edit it locally."
        )
    config = json.loads(path.read_text(encoding="utf-8"))
    validate_config(config)
    return config


def validate_config(config: dict[str, Any]) -> None:
    token = str(config.get("token", ""))
    if len(token) < MIN_TOKEN_LENGTH or token == "CHANGE-ME":
        raise ValueError(f"config.token must be a private random value with at least {MIN_TOKEN_LENGTH} characters")
    roots = config.get("allowed_roots")
    if not isinstance(roots, list) or not roots:
        raise ValueError("config.allowed_roots must contain at least one approved folder")
    agents = config.get("agents")
    if not isinstance(agents, dict) or not agents:
        raise ValueError("config.agents must contain at least one allowlisted agent")


def allowed_cwd(cwd: str | Path, allowed_roots: list[str]) -> Path | None:
    candidate = Path(cwd).expanduser().resolve()
    for root in allowed_roots:
        approved = Path(root).expanduser().resolve()
        if candidate == approved or approved in candidate.parents:
            return candidate
    return None


def render_template(template: list[Any], params: dict[str, Any]) -> list[str]:
    rendered: list[str] = []
    for part in template:
        text = str(part)
        for key, value in params.items():
            text = text.replace("{" + key + "}", str(value))
        missing = PLACEHOLDER_RE.search(text)
        if missing:
            raise ValueError(f"missing parameter: {missing.group(1)}")
        rendered.append(text)
    return rendered


class JobStore:
    def __init__(self, log_dir: Path) -> None:
        self.log_dir = log_dir
        self.jobs: dict[str, dict[str, Any]] = {}
        self.processes: dict[str, subprocess.Popen[str]] = {}
        self.lock = threading.Lock()

    def create(self, agent: str, action: str) -> str:
        job_id = uuid.uuid4().hex[:12]
        with self.lock:
            self.jobs[job_id] = {
                "id": job_id,
                "agent": agent,
                "action": action,
                "status": "queued",
                "created": time.time(),
            }
        return job_id

    def get(self, job_id: str) -> dict[str, Any] | None:
        with self.lock:
            job = self.jobs.get(job_id)
            return dict(job) if job else None

    def list_recent(self, limit: int = 20) -> list[dict[str, Any]]:
        with self.lock:
            return [dict(job) for job in list(self.jobs.values())[-limit:]]

    def update(self, job_id: str, **values: Any) -> None:
        with self.lock:
            if job_id in self.jobs:
                self.jobs[job_id].update(values)

    def cancel(self, job_id: str) -> bool:
        with self.lock:
            proc = self.processes.get(job_id)
            job = self.jobs.get(job_id)
            if not job or job.get("status") not in {"queued", "running"}:
                return False
            job.update(status="cancelled", finished=time.time())
        if proc and proc.poll() is None:
            proc.kill()
        return True

    def run(self, job_id: str, argv: list[str], cwd: Path, timeout_seconds: int) -> None:
        self.log_dir.mkdir(parents=True, exist_ok=True)
        log_path = self.log_dir / f"{job_id}.log"
        self.update(job_id, status="running", started=time.time())
        exit_code: int | None = None
        status = "failed"
        try:
            with log_path.open("w", encoding="utf-8") as log:
                log.write("CMD: " + " ".join(argv) + "\n")
                log.write(f"CWD: {cwd}\n\n")
                log.flush()
                proc = subprocess.Popen(
                    argv,
                    cwd=str(cwd),
                    stdout=log,
                    stderr=subprocess.STDOUT,
                    text=True,
                )
                with self.lock:
                    self.processes[job_id] = proc
                    if job_id in self.jobs:
                        self.jobs[job_id]["pid"] = proc.pid
                try:
                    exit_code = proc.wait(timeout=timeout_seconds)
                    status = "done" if exit_code == 0 else "failed"
                except subprocess.TimeoutExpired:
                    proc.kill()
                    exit_code = proc.wait()
                    status = "timeout"
        except Exception as exc:  # noqa: BLE001 - prototype records the failure in the job log
            with log_path.open("a", encoding="utf-8") as log:
                log.write(f"\nBRIDGE ERROR: {exc}\n")
        finally:
            with self.lock:
                self.processes.pop(job_id, None)
                current = self.jobs.get(job_id, {})
                if current.get("status") != "cancelled":
                    current.update(status=status, exit_code=exit_code, finished=time.time())
                record = dict(current)
            with (self.log_dir / "jobs.jsonl").open("a", encoding="utf-8") as audit:
                audit.write(json.dumps({**record, "argv": argv, "cwd": str(cwd)}) + "\n")


def make_handler(config: dict[str, Any], store: JobStore) -> type[BaseHTTPRequestHandler]:
    token = str(config["token"])

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *_args: Any) -> None:
            pass

        def send_json(self, code: int, obj: dict[str, Any]) -> None:
            body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def authed(self) -> bool:
            supplied = self.headers.get("X-Bridge-Token", "")
            auth = self.headers.get("Authorization", "")
            if auth.lower().startswith("bearer "):
                supplied = auth[7:].strip()
            return secrets.compare_digest(supplied, token)

        def do_GET(self) -> None:  # noqa: N802 - BaseHTTPRequestHandler API
            if self.path == "/health":
                return self.send_json(200, {"ok": True, "service": "agent-bridge", "version": "prototype"})
            if not self.authed():
                return self.send_json(401, {"error": "unauthorized"})
            if self.path == "/status":
                return self.send_json(
                    200,
                    {
                        "ok": True,
                        "machine": config.get("machine_name", "local-machine"),
                        "agents": sorted(config.get("agents", {}).keys()),
                        "allowed_roots": config.get("allowed_roots", []),
                        "jobs": store.list_recent(),
                    },
                )
            if self.path.startswith("/jobs/"):
                job_id = self.path.split("/")[2]
                job = store.get(job_id)
                if not job:
                    return self.send_json(404, {"error": "job not found"})
                log_path = store.log_dir / f"{job_id}.log"
                tail = log_path.read_text(encoding="utf-8", errors="replace")[-8000:] if log_path.exists() else ""
                return self.send_json(200, {**job, "log_tail": tail})
            return self.send_json(404, {"error": "not found"})

        def do_POST(self) -> None:  # noqa: N802 - BaseHTTPRequestHandler API
            if not self.authed():
                return self.send_json(401, {"error": "unauthorized"})
            length = int(self.headers.get("Content-Length", 0))
            try:
                data = json.loads(self.rfile.read(length) or b"{}")
            except json.JSONDecodeError:
                return self.send_json(400, {"error": "invalid json"})

            if self.path == "/jobs":
                agent = str(data.get("agent", ""))
                action = str(data.get("action", "run"))
                params = data.get("params", {})
                if not isinstance(params, dict):
                    return self.send_json(400, {"error": "params must be an object"})
                spec = config.get("agents", {}).get(agent, {}).get(action)
                if not spec:
                    return self.send_json(400, {"error": f"unknown agent/action: {agent}/{action}"})
                cwd = allowed_cwd(data.get("cwd", config["allowed_roots"][0]), config["allowed_roots"])
                if cwd is None:
                    return self.send_json(403, {"error": "cwd not in allowed_roots"})
                try:
                    argv = render_template(spec, params)
                except ValueError as exc:
                    return self.send_json(400, {"error": str(exc)})
                job_id = store.create(agent, action)
                timeout = int(config.get("job_timeout_seconds", 1800))
                threading.Thread(target=store.run, args=(job_id, argv, cwd, timeout), daemon=True).start()
                return self.send_json(202, {"id": job_id, "status": "queued"})

            if self.path.startswith("/jobs/") and self.path.endswith("/cancel"):
                job_id = self.path.split("/")[2]
                if store.cancel(job_id):
                    return self.send_json(200, {"id": job_id, "status": "cancelled"})
                return self.send_json(409, {"error": "job is not running"})

            return self.send_json(404, {"error": "not found"})

    return Handler


def main(argv: list[str] | None = None) -> int:
    args = argv or sys.argv[1:]
    config_path = Path(args[0]).expanduser() if args else Path(__file__).with_name("config.json")
    try:
        config = load_config(config_path)
    except Exception as exc:  # noqa: BLE001 - CLI should print a clear setup error
        print(f"Configuration error: {exc}", file=sys.stderr)
        return 2

    host = str(config.get("bind_host", DEFAULT_BIND_HOST))
    port = int(config.get("port", DEFAULT_PORT))
    log_dir = Path(config.get("log_dir", Path(__file__).with_name("logs"))).expanduser()
    store = JobStore(log_dir)
    server = ThreadingHTTPServer((host, port), make_handler(config, store))
    print(f"AGNT BRDGE prototype listening on http://{host}:{port}")
    print("Only /health is unauthenticated. Do not expose this prototype to the public internet.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
