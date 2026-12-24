# AGNT BRDGE

> **Give your personal AI agent hands on every computer you own — safely.**

AGNT BRDGE is a local-first bridge between always-on personal agents and the computers you actually own. It lets an agent retrieve files, inspect projects, run jobs, dispatch local coding agents and, in later phases, control desktop apps across a fleet of Windows, macOS and Linux machines.

The core is agent-neutral and Model Context Protocol (MCP)-first. The first onboarding path is Muse, because Muse can reach a bridge privately inside your Tailscale network. ChatGPT dots, Claude Duet, Gemini Agent/Minis and other MCP clients are designed for through an optional public MCP gateway with OAuth 2.1.

> **Status: pre-alpha.** This repository currently contains the product architecture, security model, roadmap and a sanitized Python prototype of the allowlist-based local-agent runner. The cross-platform node, file access, public gateway, desktop control and installers are not released yet. Do not expose the prototype to the public internet.

## Why

Your personal agent lives in the cloud. Your files, projects, local agents and creative tools live on your machines.

AGNT BRDGE connects those worlds without turning your computer into an unrestricted remote shell:

- **Fleet, not one PC** — route work to the machine that has the file, the GPU, the operating system or the local agent you need.
- **Agent-of-agents** — dispatch Antigravity, Codex, Claude Code, Qwen, Junie, OpenCode, Aider, Goose and future local agents with scoped modes.
- **Permission leases** — Observe, Assist, Operate and Full Send modes per agent, machine, folder, app, tool and time window.
- **Evidence by default** — job timeline, logs, diffs, artifacts, exit codes and audit export.
- **Private by default** — loopback plus Tailscale Serve for private clients; public gateway only when you explicitly enable cloud-agent access.
- **Instant pause** — revoke one agent, one machine or everything, and stop running jobs.

## Planned capabilities

### Phase 1 — Files on the go

- machine status and capability discovery
- file list, search, metadata, read and download
- upload, write, edit, move, copy and trash
- approved roots, secret deny rules, approvals and audit
- Muse setup and verification flow

### Phase 2 — Hands

- shell jobs and persistent sessions
- process list/kill, app launch/focus, clipboard and notifications
- improved local-agent dispatch with streaming logs and worktrees
- offline queue and sleep/wake awareness

### Phase 3 — Eyes and GUI

- window list, screenshots and accessibility-tree inspection
- semantic click/type first, mouse/keyboard fallback
- blocked apps, visible activity overlay and per-task approval

### Phase 4 — Fleet

- multi-machine registry and capability routing
- cross-machine jobs and artifact handoff
- mobile approvals, permission leases and evidence bundles
- optional hosted relay for cloud agents

## Architecture

```text
Muse / local MCP client
        |
        | private Tailscale Serve
        v
+-------------------+        +----------------------+
| Policy + approvals| -----> | Fleet routing        |
+-------------------+        +----------------------+
        ^                              |
        |                              v
ChatGPT / Claude / Gemini      Windows node / Mac node / Linux node
        |                              |
        | public MCP gateway           +-- files
        | OAuth 2.1                    +-- shell + processes
        +------------------------------+-- desktop control
                                       +-- local agents
```

See [ARCHITECTURE.md](ARCHITECTURE.md), [THREAT_MODEL.md](THREAT_MODEL.md) and [docs/provider-matrix.md](docs/provider-matrix.md).

## Prototype

The current prototype in [`prototype/python`](prototype/python) is an allowlist-only local-agent runner:

- binds to loopback by default;
- requires a bearer token for every endpoint except `/health`;
- runs only command templates from local configuration;
- restricts working directories to approved roots;
- logs every job;
- has no free shell and no public-internet mode.

It is a protocol and safety prototype, not the final product.

## Security

This is remote-access software. Treat it that way.

- Never paste bridge tokens into chat.
- Never expose the prototype directly to the public internet.
- Keep secret files outside approved roots.
- Review [SECURITY.md](SECURITY.md) and [THREAT_MODEL.md](THREAT_MODEL.md) before running anything.

## Roadmap

See [ROADMAP.md](ROADMAP.md). The dependency order is deliberate: security model and repo foundation first, files second, shell/processes third, GUI fourth, fleet polish last.

## Name and license

The project name is **AGNT BRDGE**, with the descriptive subtitle “Agent Bridge for Muse and MCP clients”. It is licensed under the Apache License, Version 2.0. See [LICENSE](LICENSE), [NOTICE](NOTICE) and [docs/naming-and-license.md](docs/naming-and-license.md).

## Disclaimer

This is an unofficial community project. It is not affiliated with or endorsed by Meta, OpenAI, Anthropic, Google, Tailscale or any local-agent vendor.
