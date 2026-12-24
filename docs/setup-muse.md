# Muse Setup Sketch

This is the target onboarding flow. It is not a released installer yet.

1. Install Agent Bridge on the computer.
2. Start the node; it binds to loopback by default.
3. Choose approved roots and the default permission mode. Start with Observe or Assist.
4. Enable Tailscale Serve for the node so Muse can reach it privately inside your tailnet.
5. Pair Muse with a short code or QR flow.
6. Store the bridge credential through Muse's secure credential entry. Never paste it into chat.
7. Run verification:
   - health check;
   - machine status;
   - harmless file search in an approved root;
   - echo job;
   - pause/resume test;
   - audit log check.
8. Only then enable write, shell, desktop or Full Send scopes.

## Setup prompt draft

```text
Connect to my AGNT BRDGE node through the private Tailscale address I provide.
First run health and status only. Confirm the machine name, operating system,
approved roots, available local agents and current permission mode.
Do not read files, run shell commands or change anything until I approve the scope.
Store credentials only through secure credential entry, never in chat.
```
