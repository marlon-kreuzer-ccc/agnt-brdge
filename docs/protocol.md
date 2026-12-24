# Protocol Sketch

## Surfaces

- **MCP Streamable HTTP** for cloud and generic MCP clients.
- **REST/OpenAPI** for local tooling, panel and debugging.
- **Local stdio MCP** for desktop clients that launch tools locally.

All surfaces call the same policy engine and tool implementations. No surface bypasses permissions.

## Tool groups

### Machines

- `machines_list`
- `machine_status`
- `machine_capabilities`
- `machine_doctor`

### Files

- `files_list`
- `files_search`
- `files_read`
- `files_download`
- `files_write`
- `files_edit`
- `files_move`
- `files_trash`

### Jobs and shell

- `jobs_start`
- `jobs_status`
- `jobs_logs`
- `jobs_cancel`
- `shell_run`
- `shell_session_start`
- `shell_session_send`

### Local agents

- `agents_list`
- `agents_dispatch`
- `agents_status`
- `agents_result`

### Desktop

- `desktop_windows`
- `desktop_screenshot`
- `desktop_accessibility_tree`
- `desktop_click`
- `desktop_type`
- `apps_launch`
- `clipboard_read`
- `clipboard_write`
- `notify`

## Result evidence

Mutating tools return:

- agent identity;
- machine identity;
- permission mode/lease used;
- start/finish timestamps;
- exit code where applicable;
- changed files or artifacts;
- audit event ID;
- warnings, redactions and denied sub-actions.
