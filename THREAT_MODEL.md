# Threat Model

## Assets

- files and project data on user machines;
- credentials, tokens, SSH keys, browser sessions and password-manager data;
- local agent accounts and their subscriptions;
- desktop sessions, clipboard, screenshots and notifications;
- integrity of code, documents and creative projects;
- availability of the user's computers;
- audit evidence.

## Actors

- the machine owner;
- trusted personal agents acting for the owner;
- less-trusted or narrowly scoped agents;
- malicious websites, documents, repositories or prompts trying to steer an agent;
- network attackers scanning public endpoints;
- a compromised provider account or connector token;
- another local user or process on the same machine;
- the project maintainers and release infrastructure.

## Trust boundaries

1. Cloud agent → public MCP gateway.
2. Muse/local client → private tailnet endpoint.
3. Gateway/router → local node.
4. Local node → filesystem, shell, desktop and local agents.
5. Local agent → project files and external services.
6. Release pipeline → installer/binary on the user's machine.

## Main threats and controls

| Threat | Control |
|---|---|
| Stolen connector token | per-agent identity, short-lived OAuth tokens, scopes, revocation, rate limits, audit alerts |
| Prompt injection in files/webpages | deterministic policy, secret deny rules, approvals for destructive/high-risk actions, redaction |
| Path traversal / symlink escape | canonical path checks, approved roots, symlink resolution before access |
| Secret exfiltration | hard-deny secret stores, result redaction, no token passthrough, screenshot/clipboard scopes |
| Destructive shell command | command risk classification, approvals, trash-by-default, dry-run/diff, process-tree kill |
| Two agents editing the same repo | resource locks/leases, worktrees, queueing, conflict reporting |
| Public endpoint scanning/abuse | OAuth, rate limits, request size limits, timeouts, no unauthenticated tools |
| Compromised local agent | scoped working directories, agent modes, changed-file evidence, no bridge credential access |
| Malicious release | signed builds, checksums, reproducible release process, dependency pinning |
| Audit tampering | append-only local audit, export hashes, later hash-chained evidence |

## Non-goals

- Protecting a machine that is already fully compromised by malware running as the owner.
- Making an unsafe Full Send grant safe after the user explicitly approved it.
- Hiding from the owner what their own agents did.
- Multi-account quota pooling or bypassing provider limits.
- Accessing computers without the owner's explicit permission.

## Safe defaults

- Private transport first.
- Observe mode first.
- Approved roots first.
- No public gateway until explicitly enabled.
- No permanent delete by default.
- No screenshot, clipboard or GUI input without explicit scope.
- Pause/kill visible in the panel and tray/menu bar.
