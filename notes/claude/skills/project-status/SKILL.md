---
name: project-status
description: Give Mark an overview of the project in the current folder and where it has got to - what it is, recent work, what is uncommitted or in flight, open questions, next steps - then offer to keep a short status note in the project's CLAUDE.md. Use whenever he asks "give me an overview of this project", "where have we got to?", "what's the status?", "when did I last work on this?", "what was I doing here?", or starts a session in a project with a request to catch up.
---

# Project status

Mark often opens a session with "give me an overview of this project". Answer from small, accurate sources
rather than reading the whole repo, and leave a status note behind so next time is quicker.

## 1. Gather (read only)

Run these in parallel where you can:

- **The project's own notes:** `CLAUDE.md` (look for a `## Status` section first), `README*`, and any plan or
  status files (`docs/*plan*`, `WORKPLAN.md`, `TODO*`, `notes/`, `design_docs/`). Skim; don't read everything.
- **Git**, if it is a repo: branch, ahead/behind the remote (`git fetch -q` first), `git status --short`,
  `git log --since="3 weeks ago" --format='%h %ad %s' --date=short`, and `git stash list`. If the remote is
  GitHub, `gh pr list` and `gh issue list --limit 10` (gh may be at `~/.pixi/bin/gh`).
- **Recent Claude sessions in this folder**, under both accounts:
  ```sh
  python3 -I ~/notes/claude/skills/project-status/last_sessions.py      # this folder, last 5
  python3 -I ~/notes/claude/skills/project-status/last_sessions.py -n 10 /path/to/project
  ```
  It prints each session's title, dates, first and last prompt and the end of its last reply. Look for work
  left half-done and questions that were never answered.
- **Related projects:** if the notes mention a counterpart elsewhere (a JASMIN checkout, an Overleaf folder, a
  data repo), say so; don't go and read it unless asked.

## 2. Report

Keep it short, in this order:

1. **What it is**, in one or two sentences.
2. **Where it has got to:** the last few things done, with dates.
3. **In flight:** uncommitted changes, unpushed commits, open PRs, running jobs, half-finished session work.
4. **Waiting on Mark:** questions sessions left open, decisions noted as pending.
5. **Suggested next steps** (two or three).

Say where each point came from when it isn't obvious (a commit, a note, a session on a given date). If the notes
and git disagree, say so rather than picking one.

## 3. Offer to update the status note

Offer to write or refresh a `## Status` section in the project's `CLAUDE.md` (create the file if there isn't
one): 10–20 lines, dated, covering what it is, where it has got to, what's in flight and what's next. Check for
Mark's edits before writing (global rule), and commit it only if the repo's normal practice is to commit such
changes or Mark says so.
