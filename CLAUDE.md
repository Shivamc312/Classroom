@AGENTS.md

## Claude Code specifics
- Subagents: `.claude/agents/` (librarian, principal, teachers). Skills: `/counselor`, `/exam`
  (`.claude/skills/`). All of them are wrappers around `school/staff/*.md`, which is the source of truth.
