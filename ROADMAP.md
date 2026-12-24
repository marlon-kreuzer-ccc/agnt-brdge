# Roadmap

The order is dependency-driven. Later phases assume the safety and evidence layers from earlier phases.

## Phase 0 — Repository foundation

- [x] Product thesis and competitor research
- [x] Architecture and threat model
- [x] Permission model
- [x] Provider matrix for Muse, ChatGPT dots, Claude Duet and Gemini
- [x] Sanitized Python prototype
- [x] Final name: AGNT BRDGE
- [x] License decision: Apache-2.0
- [x] Repository owner: personal GitHub account `marlon-kreuzer-ccc`
- [ ] Verify `agnt-brdge` slug at repository creation
- [ ] GitHub repository creation and branch protection
- [ ] Private vulnerability reporting
- [ ] CI for tests and documentation checks

## Phase 1 — Files on the go

Goal: “Get me that file from my MacBook” works safely.

- [ ] Cross-platform node skeleton
- [ ] Machine status and capability discovery
- [ ] Approved-root file list/search/read/download
- [ ] Upload/write/edit/move/copy/trash
- [ ] Secret deny rules and symlink-escape tests
- [ ] Audit log and local panel
- [ ] Muse private setup flow
- [ ] MCP file tools with honest annotations

## Phase 2 — Hands

Goal: agents can do real local work without GUI automation.

- [ ] Shell jobs with timeout, cancellation and streaming logs
- [ ] Persistent sessions
- [ ] Process list/kill
- [ ] App launch/focus, clipboard and notifications
- [ ] Local-agent adapters with detection, modes and worktrees
- [ ] Offline queue and sleep/wake state
- [ ] Public MCP gateway with OAuth 2.1
- [ ] Provider spike tests: ChatGPT dots, Claude Duet, Gemini

## Phase 3 — Eyes and GUI

Goal: desktop control where APIs do not exist.

- [ ] Window list and screenshots
- [ ] Accessibility-tree inspection
- [ ] Semantic click/type
- [ ] Mouse/keyboard fallback
- [ ] Blocked apps and visible activity overlay
- [ ] Creative presets: Reaper, Blender, DaVinci Resolve, Adobe

## Phase 4 — Fleet product

Goal: one personal agent can use every computer as one system.

- [ ] Multi-machine registry and capability routing
- [ ] Cross-machine artifact handoff
- [ ] Mobile approvals
- [ ] Permission leases and resource locks
- [ ] Signed installers and auto-update
- [ ] Optional hosted relay
- [ ] MCP registry/provider directory submissions
- [ ] Demo video and documentation site

## Explicit non-goals

- Multi-account quota pooling.
- Bypassing provider plan, region or safety limits.
- Unrestricted remote shell as the default.
- Telemetry or a mandatory hosted account.
- Accessing machines without explicit owner permission.
