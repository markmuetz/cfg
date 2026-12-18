---
name: launch
description: Start or open one of Mark's apps, websites, demos or games so he can use it - "launch the site", "open the demo", "launch the app", "can you launch <game>", "start the drill UI". Covers finding how the project runs, starting it in the background, checking it is up, telling him where it is and how to stop it, and recording the recipe in the project's CLAUDE.md so the next launch is instant.
---

# Launch

Mark asks for the same launches again and again (sites, demos, games, a VR app). The aim is one quick launch,
and a recipe left behind so the next one needs no detective work.

## 1. Find the recipe

In order, stop at the first that answers it:

1. A `## Run` (or "Running", "Launch") section in the project's `CLAUDE.md`.
2. A project skill about launching (`.claude/skills/`).
3. `README*`, then `package.json` scripts (`dev`, `preview`, `start`), `Makefile`, `pyproject.toml`
   (`[project.scripts]`), `justfile`, or a `scripts/` folder.
4. Recent sessions in this folder that launched it (see the `project-status` skill's `last_sessions.py`).

## 2. Check whether it is already running

Look for the process or the port before starting a second copy (`lsof -iTCP -sTCP:LISTEN -nP | grep <port>`,
`pgrep -fl <name>`). If it is running, just give Mark the address or bring the window forward.

## 3. Start it

- Run servers and long-lived apps in the background so the session stays usable, and keep the task id.
- Do any one-off setup the recipe needs (`npm install`, `uv sync`, a data build) only if it is missing, and say
  if it will take long or download a lot.
- Then confirm it is actually up: the port answers (`curl -sI http://localhost:<port>`), the process is alive,
  or the window or device shows it. Don't report success from the start command alone.

## 4. Report

Say where it is (URL, window, device), how to stop it (or offer to), and anything unusual (a different port,
a warning, heavy CPU). For devices (e.g. a Quest headset over USB), say what Mark needs to do physically.

## 5. Record the recipe

If the project's `CLAUDE.md` has no run recipe, or it was wrong, add or fix a short `## Run` section: the
commands, the address, how to stop it, and any gotcha you hit. Three to six lines. Check for Mark's edits
first (global rule).
