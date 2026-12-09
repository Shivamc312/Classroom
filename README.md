# 🏫 Classroom: a personal interview-prep school for AI coding tools

A team of AI staff that interviews you, researches the job market for your target role, builds a
self-paced plan, teaches you, grades you like an interviewer, runs realistic mock hiring loops and
remembers your whole learning history. **You write all the code yourself.** Staff are forbidden
from giving you solutions.

Works with **Claude Code, OpenCode, Codex and Cursor**. They all read the same `AGENTS.md` and
`school/` files.

## Staff
| Role | What they do |
|---|---|
| 🧭 Counselor | Reads your resume, asks about target role, salary and deadline, researches postings, pay bands and interview formats → strategy → registers you (name, email, GitHub → Student ID) |
| 📚 Librarian | Official, current docs + papers for every subject → `book/`, with a catalogue of every source |
| 👩‍🏫 Teachers (8) | python, dsa, backend, devops, llm, rag, ml, agents: lessons, timed practice, explain-backs, doubts, hints |
| 🎓 Principal | Runs and grades your code /10, live authorship check, feedback, report cards, dashboard, graduation |
| 📝 Exam Center | Weekly checkpoints · full hiring simulation for a real JD: resume screen → interview loop → offer / no offer |

## Commands (same in every tool)
```
counselor              enrol: counselling → strategy → registration
start day N            lesson + practice for the next topic
start ex3 / done ex3   time an exercise
review practice1       grading + "walk me through your code" authorship check
<any question>         doubts: answered fully (exercise doubts get one hint)
checkpoint             weekly timed mixed test → readiness score
exam                   paste a JD → resume screen → interview loop → verdict
show dashboard         progress, speed, readiness, exam results
graduation check       are you ready? → final report
end session            save progress + history → you run school/tools/save.sh
```

| Tool | Start | Native extras |
|---|---|---|
| Claude Code | `claude` | `/counselor`, `/exam` skills; subagents in `.claude/agents/` |
| OpenCode | `opencode` | subagents in `.opencode/agents/`; `counselor` / `exam` primary agents (Tab) |
| Codex | `codex` | `$counselor`, `$exam` skills in `.agents/skills/` |
| Cursor | open the folder, Agent chat | `.cursor/rules/classroom.mdc` always on; `/counselor`, `/exam`, `/review`, `/checkpoint` commands |

All tools read `AGENTS.md` (Claude Code via `CLAUDE.md` → `@AGENTS.md`).

## Layout
```
AGENTS.md                  rules + commands for every tool (single source)
school/handbook.md         shared staff rules: ownership, doubts, spaced repetition, authorship, graduation
school/staff/*.md          one file per staff role (source of truth)
school/templates/          blank profile, strategy, history, stories, dashboard, …
school/tools/              sync_adapters.py · fetch_library.py · check_library.py
book/<subject>/README.md   library catalogue (downloads are git-ignored; fetch_library.py restores them)
student/                   registration (private), profile, research, strategy, history, stories
subjects/<subject>/        notes.md, practice.md, doubts.md, practiceN/ (YOUR code)
feedback/                  practice feedback, report cards, timelogs, dashboard.md
exams/<date>-<role>/       JD, resume screen, rounds, verdict · checkpoints
progress.md                where you are
.claude/ .opencode/ .agents/ .cursor/   generated wrappers. Don't edit; run sync_adapters.py
```

## Set up for a new student
1. Clone the repo. It contains only the school, and your personal data is never in it.
   `school/tools/save.sh` keeps your data in a separate private repo (`.git-data`); add your own private
   remote with `git --git-dir=.git-data remote add origin <your-private-repo-url>`.
2. `python3 school/tools/fetch_library.py` (downloads the library, a few hundred MB).
3. Open in your tool and type `counselor`.

Edited a staff file or added a teacher? Run `python3 school/tools/sync_adapters.py`.
