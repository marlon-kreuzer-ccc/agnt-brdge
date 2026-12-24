# Provider Matrix

Checked: 2026-12-24. Provider availability changes quickly; every badge in the README must be backed by a live test before publication.

| Client | Route | Transport | Status | Notes |
|---|---|---|---|---|
| Muse | Custom connector / skill | Private Tailscale Serve | Primary path | Best fit: Muse can join the user's tailnet and store credentials securely. |
| ChatGPT dots | ChatGPT plugin with MCP server | Public MCP gateway + OAuth 2.1 | Spike required | Dots use account plugins; custom MCP inside dots must be tested per plan. |
| Claude Duet | Claude custom connector | Public MCP gateway + OAuth 2.1 | Spike required | Duet inherits Claude connectors; background/routine use of custom MCP needs live verification. Regional limits apply. |
| Gemini Agent / Personal Minis | Custom app / Workspace connector | Public MCP gateway + OAuth 2.1 | Spike required | Personal Minis can use admin-approved external MCP; Team Minis cannot yet. Consumer limits apply. |
| Claude Code / Codex / Gemini CLI / Antigravity | Local MCP or REST | Loopback / tailnet | Supported design | Useful for development and local-agent orchestration. |
| Generic MCP clients | MCP Streamable HTTP | Private or public gateway | Supported design | Tool annotations and OAuth behaviour must follow the MCP specification. |

## Compatibility rules

- Do not claim provider support from documentation alone.
- Test interactive chat, scheduled/background work and approval behaviour separately.
- Record plan, region, date and exact setup path for every provider test.
- If a provider blocks background connector use, say so plainly and offer the interactive path only.
- Never build quota pooling or plan/region bypasses.
