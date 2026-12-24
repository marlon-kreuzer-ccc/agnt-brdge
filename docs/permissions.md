# Permission Model

## Modes

### Observe

For status checks and retrieval.

- machine status and capabilities;
- file list/search/read inside approved roots;
- job status and logs;
- no shell, no writes, no GUI input;
- screenshots only with a separate explicit scope.

### Assist

For everyday delegated project work.

- write/edit inside approved roots;
- allowlisted jobs and local-agent dispatch;
- file move/copy/trash;
- approvals for shell, permanent delete, secret-adjacent paths and broad batch changes.

### Operate

For broader work across apps and machines.

- wider file/app/process access;
- time-boxed leases per machine, folder, app and tool;
- desktop control with visible activity indicator;
- approvals for destructive, financial, credential or external-send actions.

### Full Send

For power users who explicitly want maximum automation.

- broad access across granted machines;
- still authenticated, scoped by identity, audited, pausable and revocable;
- never the default;
- separate confirmation when enabling and when extending scope.

## Leases

A lease grants a specific agent a specific capability for a specific scope and time.

Examples:

- Muse may read `~/Documents/Projects` on the MacBook for 24 hours.
- A ChatGPT dot may run builds in one repository on the Windows PC until revoked.
- A Gemini Mini may retrieve files from Downloads but may not use shell or screenshots.

## Locks

Write and desktop-control operations take resource locks:

- repository lock for edits/builds that mutate a working tree;
- desktop lock for GUI control;
- file lock for large transfers or edits;
- machine lock for reboot, shutdown or installer actions.

Locks expire, can be released by the owner and are visible in the panel.
