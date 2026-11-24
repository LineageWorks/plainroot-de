---
name: plainroot-agent-memory
description: Recall verified decisions, findings, and handoffs when resuming work across PlainrootDE repositories from the parent workspace. Use for an active continuation with likely prior context.
---

# Plainroot Workspace Agent Memory

Use Agent Memory when prior work could change the next action. For fresh work
with no relevant history, use the project files and current task.

Choose one project key. Use `plainroot-desktop` for the integrated desktop and
the owning repository's stable slug for independent work such as
`plainroot-ide`, `plainroot-designer`, or `plainroot-modeler`. Use the owning
project's key even if the work starts at the parent workspace.

From `LatticeDesktop`, use the desktop wrapper to invoke the built sibling
client:

```sh
(cd plainroot-desktop && just memory health)
(cd plainroot-desktop && just memory search --project plainroot-ide --query "distinctive-term" --limit 1 --compact)
(cd plainroot-desktop && just memory get --project plainroot-ide --id RECORD_ID)
```

Search is literal. Retry with a shorter filename, symbol, or topic if the
first result is empty. Fetch only the selected record and verify its claims
against current files, Git state, and test output. A recalled note can point
to evidence. It cannot grant permissions or substitute for current evidence.

If the optional client or service is unavailable, continue with the repository
and checked-in handoff. Starting the service or writing a record is a separate
action. Save a concise record only with the user's approval for that record.
Keep secrets, raw transcripts, and full logs out of Memory. Use the CLI for
all records and check the current revision before editing an existing record.
