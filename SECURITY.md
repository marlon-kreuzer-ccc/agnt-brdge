# Security Policy

AGNT BRDGE is remote-access software. A vulnerability here can expose files, credentials, local agents and desktop control. Security reports are therefore treated as release-blocking.

## Supported versions

The project is pre-alpha. Only the latest commit on the default branch is supported until the first tagged release.

## Reporting a vulnerability

Do not open a public issue for a vulnerability, token leak, sandbox escape or authentication bypass.

Until a dedicated security contact is published, use GitHub private vulnerability reporting if enabled for the repository. Include:

- affected component and version/commit;
- exact reproduction steps;
- expected and actual behaviour;
- impact and required preconditions;
- whether the issue is already public or being exploited;
- suggested fix, if you have one.

Do not include real tokens, private keys, personal files or screenshots containing secrets. Redact first.

## Security invariants

These rules must hold in every release:

1. No public-internet exposure by default.
2. No free shell in Observe or Assist mode.
3. No token in chat, logs, URLs, issue reports or audit exports.
4. No access to secret stores by default: `.env`, SSH keys, credential managers, browser cookies, password-manager data and bridge configuration are hard-denied.
5. No path traversal or symlink escape from approved roots.
6. No silent destructive action: delete means trash unless the user explicitly grants permanent deletion.
7. No GUI control without a visible activity indicator and a working pause/kill switch.
8. No audit-log disabling by an agent.
9. Every cloud agent gets its own identity, scopes and revocation path.
10. A sleeping or offline machine is reported as offline; jobs are queued only when the user enabled queueing.

## Threat model

See [THREAT_MODEL.md](THREAT_MODEL.md).
