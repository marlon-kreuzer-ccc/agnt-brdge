# Contributing

Thanks for helping build AGNT BRDGE. This project touches files, shells, desktops and credentials, so contributions are reviewed for safety as strictly as for functionality.

## Before you start

- Read [ARCHITECTURE.md](ARCHITECTURE.md), [SECURITY.md](SECURITY.md) and [THREAT_MODEL.md](THREAT_MODEL.md).
- Open or comment on an issue before large changes.
- Do not add telemetry, public relays, account systems or provider-specific hacks without a design discussion.
- Do not commit tokens, personal paths, hostnames, logs, screenshots with private data or real configuration files.

## Development principles

- Agent-neutral core, provider-specific onboarding.
- MCP-first for cloud agents, private transport first for local clients.
- Deterministic policy checks before model judgement.
- Least privilege by default; Full Send is explicit, time-boxed and audited.
- Accessibility/semantic desktop control before pixel clicking.
- Evidence for every action: who, which agent, which machine, what changed, exit code, artifacts.

## Pull requests

A pull request should include:

- the user problem and the smallest change that solves it;
- tests for policy, path handling, authentication and failure modes;
- documentation updates for new tools, scopes or setup steps;
- a security note explaining what new access is granted and how it is revoked;
- screenshots or logs only with synthetic data.

## Commit style

Use clear imperative commit messages, for example:

```text
Add file search with approved-root checks
Block symlink escapes in download handler
Document ChatGPT dots connector spike
```

## Code of conduct

See [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
