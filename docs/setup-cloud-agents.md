# Cloud Agent Setup Sketch

ChatGPT dots, Claude Duet and Gemini call connectors from provider clouds. They need a public MCP gateway; a private tailnet address is not reachable for them.

## Required pieces

- public HTTPS MCP endpoint;
- OAuth 2.1 authorization with PKCE and audience-bound tokens;
- per-provider client identity;
- scopes mapped to permission modes and leases;
- rate limits, request limits and abuse controls;
- approval broker and audit attribution;
- provider-specific setup documentation and live tests.

## Deployment choices

### Self-hosted gateway

Run the gateway on an always-on machine or small server and expose it through Tailscale Funnel, Cloudflare Tunnel or a reverse proxy.

Pros: sovereign, no project-operated relay.  
Cons: the user operates an internet-facing endpoint.

### Hosted relay

Nodes connect outbound to a relay; cloud agents call the relay.

Pros: easiest onboarding, no inbound ports.  
Cons: hosting cost, account system, abuse handling and a larger trust burden.

### Hybrid

Private tailnet mode for Muse/local clients; public gateway only for cloud agents.

This is the recommended product default.
