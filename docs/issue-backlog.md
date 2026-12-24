# Issue Backlog Draft

Create these as GitHub issues after the repository exists. Order is dependency-driven.

## Foundation

1. Verify `agnt-brdge` slug availability under `marlon-kreuzer-ccc` and create the repository.
2. Add CI for Python prototype tests and Markdown link checks.
3. Add secret scanning to CI.
4. Define node identity and pairing protocol.
5. Define audit event schema.

## Phase 1 — Files

6. Implement approved-root path canonicalization.
7. Add symlink-escape and secret-deny tests.
8. Implement file list/search/read/download.
9. Implement upload/write/edit/move/trash with diffs.
10. Build local panel: machines, roots, modes, audit.
11. Add MCP file tools with annotations.
12. Write Muse setup verification flow.

## Phase 2 — Hands

13. Implement shell jobs with timeout/cancel/streaming logs.
14. Implement process list/kill.
15. Implement app launch/focus, clipboard and notifications.
16. Define local-agent adapter manifest.
17. Add adapters: Antigravity, Codex, Claude Code, Qwen, Junie, Goose.
18. Implement public MCP gateway with OAuth 2.1.
19. Provider spike: ChatGPT dots custom MCP.
20. Provider spike: Claude Duet background connector use.
21. Provider spike: Gemini Personal Mini connector use.

## Phase 3 — GUI

22. Implement window list and screenshots with scopes.
23. Implement accessibility-tree inspection.
24. Implement semantic click/type.
25. Add blocked apps and activity overlay.

## Phase 4 — Fleet

26. Implement fleet registry and capability routing.
27. Implement resource locks/leases.
28. Implement cross-machine artifact handoff.
29. Add signed installers and auto-update.
30. Evaluate hosted relay.
