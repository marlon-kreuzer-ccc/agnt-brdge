# Privacy

AGNT BRDGE is local-first.

## Default data flow

- Private mode: the agent client connects through your own Tailscale network to your own machine.
- Public gateway mode: the cloud agent connects to a gateway you enabled; the gateway routes approved tool calls to your machines.
- Hosted relay mode, if added later, must be explicit opt-in and documented separately.

## What the project collects

Nothing by default.

No telemetry, analytics, crash reporting or usage tracking is planned for the local node. If optional diagnostics are ever added, they must be opt-in, documented and easy to disable.

## What stays local

- audit logs;
- job logs and artifacts;
- file contents read by tools;
- screenshots and clipboard contents;
- local-agent outputs;
- bridge configuration and credentials.

Cloud agents necessarily receive the tool results you approve them to access. Scope agents narrowly, especially for screenshots, clipboard, documents and shell output.

## Secrets

Bridge credentials must never be pasted into chat, committed to Git, placed in URLs or written to logs. Secret files are hard-denied by default even inside approved roots.
