# Decisions

## Decided

- AGNT BRDGE is Marlon's first official GitHub project.
- Project name: **AGNT BRDGE**.
- Descriptive subtitle: “Agent Bridge for Muse and MCP clients”.
- License: **Apache License, Version 2.0**.
- Repository owner: Marlon's personal GitHub account `marlon-kreuzer-ccc`, not a separate organisation.
- Planned repository: `marlon-kreuzer-ccc/agnt-brdge` (slug availability still to verify at creation).
- The product goal is broad computer use on the go, including file retrieval from another machine.
- The core should be agent-neutral and MCP-first.
- Muse is the first onboarding path because private tailnet access is cleanest.
- ChatGPT dots, Claude Duet and Gemini are design targets through a public MCP gateway.
- Permission modes are Observe, Assist, Operate and Full Send.
- Full Send is explicit, audited, pausable and revocable; never default.
- No multi-account quota pooling.
- No telemetry or mandatory hosted account by default.

## Open

- Verify `agnt-brdge` slug availability under `marlon-kreuzer-ccc` at repository creation.
- Git commit identity for the first public commit.
- Implementation route: Go core immediately vs Python Phase 1 first.
- Hosted relay: build, partner or self-hosted only.
- First public release scope: files only vs files plus agent dispatch.
- Official trademark clearance and registrar domain check for AGNT BRDGE before paid launch or major investment; preliminary web check is in `docs/availability-check.md`.
