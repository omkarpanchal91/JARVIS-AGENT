# EDITH Security Policy

## Permission Levels

- `SAFE`: Open apps, read files, search files, summarize local documents.
- `NORMAL`: Create files, edit files, generate code, run development commands.
- `HIGH_RISK`: Delete files, send emails, shutdown/restart, registry changes, password changes,
  financial actions, and remote access.

## Approval Rule

High-risk actions require the exact approval phrase:

```text
APPROVE
```

All other responses cancel the pending operation.

## Implementation Rule

The executor must never map a high-risk natural language request directly to destructive system
commands. High-risk tools should be implemented as narrow, typed operations with validation,
preview, and audit logging.

