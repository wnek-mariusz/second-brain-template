# memory/

Cross-agent persistent memory. This directory is initially empty.

When and how it gets populated depends on the harness you use Claude Code with. Two common patterns:

1. **Harness-managed memory.** Some Claude Code harnesses (including the default Claude.ai setup) maintain a per-project memory directory elsewhere on disk and surface it as instructions in every conversation. In that case, this folder can stay empty — the memory lives outside the repo.

2. **In-repo memory.** If you want memory checked into the repo so it travels with the project, write memory files here (e.g. `user-profile.md`, `feedback-tone.md`, `project-deadlines.md`) and reference them from `CLAUDE.md` or from individual agent definitions.

## Suggested memory types

- **user** — who the user is, role, expertise, communication preferences.
- **feedback** — corrections and validated approaches; rules with **Why:** and **How to apply:** lines so future sessions can judge edge cases.
- **project** — facts about ongoing work that aren't derivable from the code or git history.
- **reference** — pointers to external systems (Linear, Grafana, Slack channels).

## What NOT to store here

- Anything derivable from reading the current project state.
- Anything already documented in `CLAUDE.md` or in subagent definitions.
- Ephemeral task state.
