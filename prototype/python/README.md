# Python Prototype

This prototype is an allowlist-only local-agent runner. It proves the safety boundary for AGNT BRDGE; it is not the final cross-platform node.

## Run locally

```bash
cp config.example.json config.json
# Edit config.json locally: private token, approved roots, allowlisted agents.
python3 bridge.py
```

The server binds to `127.0.0.1:8765` by default.

## API

- `GET /health` — unauthenticated health check.
- `GET /status` — token required.
- `POST /jobs` — token required; starts an allowlisted agent action.
- `GET /jobs/<id>` — token required; returns status and log tail.
- `POST /jobs/<id>/cancel` — token required; cancels a running job.

Authentication accepts either header:

```text
X-Bridge-Token: <private token>
Authorization: Bearer <private token>
```

## Safety rules

- Never commit `config.json`.
- Never paste the token into chat or issues.
- Do not bind to a public interface.
- Do not expose this prototype through a public tunnel.
- Keep approved roots narrow and secret files outside them.
