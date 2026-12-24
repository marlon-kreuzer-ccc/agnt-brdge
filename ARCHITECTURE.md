# Architecture

## Product boundary

AGNT BRDGE is not a model, not a chat app and not a replacement for Muse, ChatGPT, Claude or Gemini. It is the local execution layer those agents can call when work lives on the user's own computers.

The core is agent-neutral. Provider-specific code is limited to onboarding, identity mapping, tool annotations, setup documentation and compatibility tests.

## Components

### Local node

One node runs on each computer.

Responsibilities:

- machine identity and capability discovery;
- file operations inside approved roots;
- shell jobs and persistent sessions;
- process and app control;
- clipboard, notifications and system information;
- screenshot, accessibility tree and input control;
- local-agent detection and dispatch;
- audit log, job store, artifact store and log rotation;
- pause/kill switch and doctor checks.

Recommended implementation: a single Go binary with an embedded local web panel and platform adapters. The Python prototype remains the safety/protocol reference until the Go node reaches feature parity for agent dispatch.

### Policy engine

Every tool call passes through deterministic policy before execution.

Inputs:

- authenticated agent identity;
- provider/client type;
- target machine;
- requested tool and arguments;
- permission mode and active leases;
- approved roots, blocked apps and secret deny rules;
- approval state and rate limits;
- resource locks held by other agents.

Outputs:

- allow;
- allow with redaction or reduced scope;
- require approval;
- deny with a machine-readable reason.

Model judgement may explain risk, but it must not be the only enforcement layer.

### Fleet router

The router knows which machines exist, whether they are awake, what operating system they run, which folders/projects they expose, which local agents are installed and which capabilities are enabled.

Routing examples:

- “Get the contract from my MacBook” → file search on the Mac node.
- “Build this on Windows” → shell job on the Windows node.
- “Ask Codex to review this repo” → local-agent dispatch where Codex and the repo both exist.
- “Open Reaper and export the mix” → app control on the machine with Reaper and the project.

### MCP gateway

Cloud agents call connectors from provider clouds. They cannot reach a private tailnet endpoint. The optional gateway therefore exposes one public MCP Streamable HTTP endpoint protected by OAuth 2.1.

Gateway responsibilities:

- OAuth discovery, authorization and token validation;
- per-provider client identity;
- scope enforcement before routing;
- rate limits and abuse controls;
- approval broker integration;
- audit attribution per agent;
- no token passthrough to local nodes.

Deployment options:

1. self-hosted public endpoint through Tailscale Funnel, Cloudflare Tunnel or a reverse proxy;
2. hosted relay with outbound node connections;
3. hybrid: private tailnet mode for Muse/local clients, public gateway only for cloud agents.

The hybrid model is the recommended default.

### Control panel

The panel is local-first and shows:

- machines and online/sleep state;
- connected agents and permission modes;
- active leases and approvals;
- running jobs and logs;
- audit timeline and evidence bundles;
- pause/kill controls;
- doctor results and update state.

## Identity model

- Each machine has a device identity key.
- Each connected agent has a separate client identity.
- Tokens are scoped, hashed at rest where applicable, rotatable and revocable.
- OAuth tokens for the public gateway are audience-bound to the gateway resource.
- Local node credentials are never forwarded to cloud providers.

## Permission modes

| Mode | Intended use | Default access |
|---|---|---|
| Observe | status, search, read | approved roots only, no shell, no GUI input |
| Assist | everyday project work | write/edit in approved roots, allowlisted jobs/agents, approvals for shell/destructive actions |
| Operate | broader delegated work | wider files/apps/processes, time-boxed leases, approvals for high-risk actions |
| Full Send | power-user automation | broad access, still audited, pausable and revocable; never default |

See [docs/permissions.md](docs/permissions.md).

## Tool design

Tools should be small, explicit and annotated honestly:

- read-only tools declare read-only behaviour;
- destructive tools declare destructive behaviour;
- file tools return metadata and artifact references, not unbounded blobs;
- shell tools return job IDs, streaming logs, exit codes and artifacts;
- desktop tools return screenshots/accessibility snapshots only when the scope allows it;
- local-agent tools return the agent, mode, working directory, changed files and result summary.

Avoid one mega-tool with many modes. Provider agents choose better when each tool has one clear job.

## Data handling

- No telemetry by default.
- No hosted relay unless the user explicitly enables it.
- Audit logs stay on the user's machines unless exported.
- Secret deny rules run before file reads and before result return.
- Screenshots and clipboard contents are sensitive data and require explicit scopes.

See [PRIVACY.md](PRIVACY.md).
