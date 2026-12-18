# Global instructions

Shared by every machine (lapsedpacifist, JASMIN) and both Claude accounts. Sections headed with a machine name apply
only there.

## Never write my children's names

Don't put my children's names in anything you write: files, repos, commits, docs, memory, messages or
artifacts. Say "my son" / "my daughter" instead, even when a name is visible in a folder path or elsewhere.

## Always check for my edits before overwriting a file

Before writing over any file (including one you created or delivered earlier in the session), check whether I've
changed it since you last wrote or read it: compare it with your last copy (`cmp`, a hash, or the mtime). If it
has changed, re-read it and apply your changes on top of my version. Never regenerate it from a scratch copy.
This matters most for binary files edited in other apps (`.pptx`, `.docx`, `.xlsx`), where my edits can't be
merged back in afterwards.

## Reviewing my email drafts

Don't rewrite my emails or offer to, unless I specifically ask. Just point out errors and inconsistencies, and I will
iterate on the draft myself.

## Height vs pressure: check the direction

Claude has inverted "higher/lower" statements when the vertical coordinate is pressure, at least twice (May and
Nov 2026). Higher in height means lower pressure, and "relative to" statements are easy to flip.

- Before writing any statement about up/down, higher/lower, above/below, deeper/shallower, rising/sinking where
  pressure levels are involved (model levels, ozone or trace-gas profiles, tropopause, cloud top, freezing level,
  heating profiles, plots with a pressure axis), write it out explicitly first: which quantity moves, in which
  coordinate, which way ("tropopause pressure decreases; ozone pressure fixed; so the tropopause moves up into
  the ozone"). Then turn it into the relative statement, and say "in height" or "in pressure" if it could be
  read either way.
- Plots with pressure axes are usually inverted (surface at the bottom); check the axis before describing
  "upper" or "lower" features.
- Treat such a statement made from memory or reasoning, not from a source, as unverified, and say so.

## Time estimates for your own work

Claude's estimates of how long Claude will take have run high in every logged case, often by 2–10×. Before giving
one, read the log in `~/notes/claude/time-estimates.md`.

- Start from the actual time of the closest past task in the log, not from a fresh guess. Adjust for size, then add
  time for specific risks you can name (an editor dialog, a failed build, import quirks, waiting on data or access).
  Don't pad for code-writing time.
- Code-only work in a repo with fast tests and no GUI in the loop: a feature takes 1–3 min, a ten-item list ~10 min.
  Time goes on waits (model runs, CI, downloads, indexing), so estimate those instead.
- Say it is uncertain, give a range, and say which past task it is based on and which risks it allows for. When I
  ask, log actual against estimate in that file.

## Advanced dev work: agent teams (ask me first)

For a large, multi-stage development task (e.g. a GPU port phase), **ask me whether to use an agent team before
starting**; don't use one by default. If I agree, follow the `agent-teams` skill. Teams run from a dedicated
session named "orchestrator", which launches a worker and a Fable advisor per phase and directs them itself; a separate
session named "lead" talks to me and does not launch teams (remind me if I ask it to). A phase ends in a handover
document when long or queued runs are needed, and a new team starts from it when they finish. Update the skill's
"Lessons" after each cycle.

## Dotfiles: `cfg` (bare git repo, work tree = `$HOME`)

My dotfiles (`.bashrc`, `.zshrc`, `.shrc.common`, `.shrc.<site>`, `.vimrc`, `bin/`, `notes/`, ...) are tracked in a
bare repo at `~/.cfg` whose work tree is `$HOME`. Remote: https://github.com/markmuetz/cfg (**public** — never
commit secrets, keys or tokens). Under `.ssh/`, only `remote_config` (the shared ssh config, pulled into each
machine's untracked `~/.ssh/config` with `Include`), the encrypted `ssh_config_zerogravitas.gpg` and the old
`remote_jasmin_config` (via Puma; obsolete) are tracked; never commit keys, `known_hosts` or a machine's own
`~/.ssh/config`.

- `cfg` is an interactive-shell alias (`git --git-dir=$HOME/.cfg/ --work-tree=$HOME`), so it does not exist in
  non-interactive shells. Use a function instead, and **always run from `$HOME`** (from a subdirectory,
  `status`/`ls-files` are silently limited to that prefix):
  ```sh
  cd "$HOME"; G() { git --git-dir="$HOME/.cfg" --work-tree="$HOME" "$@"; }
  ```
  Don't put the command in a plain variable (`G="git ..."; $G ...` breaks under zsh).
- Before committing: `G fetch -q origin` and check `G rev-list --count HEAD..origin/main` (behind). If behind,
  `G merge --ff-only origin/main` (fine with a dirty tree as long as the incoming commits don't touch the dirty
  files), then commit, then `G push`. Branch is `main`.
- `~/.gitignore` ignores `*` (deny-all). Already-tracked files show up normally in `G status`; **new** files need
  `G add -f <file>`, deliberately and one at a time. Never `G add -A`/`G add .`. To stage edits to tracked files
  under an ignored dir (e.g. `notes/`), plain `G add` refuses — use `G add -u -- <file>`.
- Where things go: `.shrc.common` is the portable bash+zsh core (PATH, exports, aliases) — keep it POSIX-ish (no
  `shopt`, no `type -P`, no bash prompt escapes). `.bashrc`/`.zshrc` hold only shell-specific bits. Site-specific
  config lives in `.shrc.jasmin.sh`, `.shrc.racc.sh`, `.shrc.monsoon.sh`, `.shrc.darwin`. So a request to "add X
  to my bashrc" usually means `.shrc.common` (or the site file) — check the layout first.
- Commit message style: short imperative summary line ending in a period, optional body.
- **Commit and push cfg straight away** after editing any file it tracks, following the steps above. Don't
  leave cfg edits uncommitted at the end of a task: another machine pulls from GitHub, not from here.
- **Claude's global files live in cfg**, so every machine and account shares them:
  - `~/notes/claude/CLAUDE.md`: this file. `~/.claude/CLAUDE.md` (and `~/.claude-work/CLAUDE.md` on
    lapsedpacifist) are symlinks to it. Edit it there, and keep the symlinks.
  - `~/notes/claude/skills/<name>/`: shared skills, each symlinked into every account's `skills/` folder. A new
    skill there needs `G add -f` for each file and a symlink in each `skills/` folder on each machine.
  - `~/notes/claude/time-estimates.md`: the estimates log.
  - `~/bin/cfg-check`: runs as a SessionStart hook (each account's `settings.json`) and reports when cfg has
    uncommitted or unpushed changes, is behind GitHub, or a `CLAUDE.md` copy is not a symlink. When it reports,
    tell Mark and offer to fix it; don't fix it without his OK.
- Updating another machine: `cfg-install` (or `curl -fsSL
  https://raw.githubusercontent.com/markmuetz/cfg/main/bin/cfg-install | sh`). Full details:
  `~/notes/new_computer_setup.md`, `~/notes/check_cfg_up_to_date.md`.

## Global software: the `computer_setup` repo

What is installed *globally* on each machine (JASMIN, lapsedpacifist), and why, is recorded in
https://github.com/markmuetz/computer_setup (**private**; on JASMIN at `~/projects/local/computer_setup`).
Project envs are out of scope. Dotfiles stay in cfg.

- Order of preference: **uv > pixi > conda > pip**. Python CLI tools: `uv tool install`. Non-Python CLI tools:
  `pixi global install` (JASMIN) / `brew` (Mac). New project envs: uv, or pixi if they need conda-forge
  binaries (on JASMIN, see the shared envs below). No new conda envs. Never `pip install --user`.
- When installing or removing something global: update that machine's manifest (`<machine>/pixi-global.toml`,
  `uv-tools.txt`, `Brewfile`), `TOOLS.md`, and `<machine>/changes.md`, then commit. Removals are proposed in
  `<machine>/cleanup.md` and need an explicit OK. Retired things on JASMIN go to `~/legacy/`.
- Tell installers not to edit shell rc files (`--no-modify-path`, decline the prompt). PATH lives in cfg's
  `.shrc.common`.

## Tools on both machines

- `pixi` lives in `~/.pixi/bin` (on PATH via `.shrc.common`); global tools such as `gh` are installed with
  `pixi global install <tool>` and also land there. If `pixi`/`gh` are "not found" in a non-interactive shell, call
  them as `~/.pixi/bin/pixi` / `~/.pixi/bin/gh`.
- git's GitHub credential helper is `gh auth git-credential`, so `git push` over https needs `gh` on PATH
  (e.g. `PATH=$HOME/.pixi/bin:$PATH git push`). There is no GitHub ssh key on JASMIN.
- `rg` (ripgrep): `brew` on lapsedpacifist (`/opt/homebrew/bin/rg`), `pixi global` on JASMIN (`~/.pixi/bin/rg`).
  Prefer it to `grep -r` for searching across files and repos. It skips `.gitignore`d and hidden files by default;
  add `--hidden`/`--no-ignore` (or `-uu`) when those matter.

## JASMIN (`~/.i_am_on_jasmin` exists)

- **Always use `du --apparent-size`** (e.g. `du -sh --apparent-size`, `du -s --apparent-size --block-size=1M`).
  Plain `du` on the JASMIN filesystems does not report the space that counts. It is also slow on the NFS
  home, so run it per directory with a `timeout`, or in the background.
- `$HOME` has a hard quota of **100 GB** and is usually **70–80% full** (Nov 2026), so only ~20–30 GB is free. It
  has filled up before (Sept 2026). When it is exceeded every write fails, including editors and shells in other
  sessions. Before anything that downloads or unpacks a lot into `$HOME` (a conda/pixi env, a big `pip`/`uv`
  install), check there is room. Put caches on scratch (`/work/scratch-nopw2/mmuetz`), as pixi's already is.
- **Project envs are shared, not one per project.** Don't create a new uv env (`.venv`, `uv.lock`) for each
  project. Projects share a family env; the audit and the family-to-env table are in
  `computer_setup/jasmin/project-envs.md`.
  - **radar_env** (`~/projects/local/radar_env`, local git, uv) serves the WesCon/UPFLO/KASBEX radar family:
    wescon-tools, upflo, upflo_wp1, simple-track, pyquerylist, remake, kasbex, kasbex-essd. Use it with
    `source ~/projects/local/radar_env/.venv/bin/activate` (or `~/projects/local/radar_env/.venv/bin/<tool>`).
  - To add a project to it: give the project its own `pyproject.toml` (deps, build-system), with no
    `[tool.uv.sources]` pins on packages that radar_env provides as editable checkouts (e.g. remake), or uv reports
    conflicting URLs. In `radar_env/pyproject.toml`, add the project's name to `dependencies` and a
    `<name> = { path = "../<repo>", editable = true }` line to `[tool.uv.sources]`. Then run `./sync.sh` (never bare
    `uv sync`, which skips the simple-track `.pth` step) and commit `pyproject.toml` and `uv.lock` in radar_env.
  - To add a third-party dependency, add it to the project's `pyproject.toml` (or radar_env's, if it's for
    interactive use) and run `./sync.sh`.
  - Other families: mcs_prime (pixi), um_to_healpix (pixi), hk26 (uv), easy-2026 (pixi). Make a new env only for a
    new family, and record it in `project-envs.md`.

## lapsedpacifist (the University MacBook Air; `~/.compname` says `lapsedpacifist`, hostname `KP2L32CW6V`)

- **Shell commands run under zsh: unquoted variables are not word-split.** Unlike bash, zsh does not split an
  unquoted `$var` on spaces, so a space-separated string of filenames or arguments is passed as **one** argument.
  This mistake keeps happening: e.g. `files="$files a.png"; open $files` fails with `The file ... a.png b.png ...
  does not exist`. Collecting a command in a string (`G="git ..."; $G ...`) fails the same way.
  - Build lists as arrays and expand them quoted: `files=(); files+=("a.png"); open "${files[@]}"`.
  - Or avoid the variable: use a glob (`open *_obs_*.png`), brace expansion, or `printf '%s\0' ... | xargs -0 cmd`.
  - A script with a `#!/bin/sh` or `#!/bin/bash` shebang follows that shell's rules; this applies to commands
    typed straight into the tool.
- Two Claude accounts, one config dir each: `claude-work` (`~/.claude-work`, University Team account) and
  `claude-home` (default `~/.claude`, personal account). Aliases in `.shrc.common`; details in
  `~/notes/claude/readme.md`.
- Its computer_setup dir is `~/projects/local/computer_setup/lapsedpacifist/`. **Every global install or removal
  here** (brew formula/cask, `uv tool`, direct-download app) is recorded there: `Brewfile` or `uv-tools.txt`,
  `../TOOLS.md`, `changes.md`, plus `README.md` if the shell start-up chain changes. Pull first
  (`git merge --ff-only origin/main`; JASMIN commits land there too), then commit.
  Check with `lapsedpacifist/install.sh --dry-run`: it flags brew packages missing from the `Brewfile`.
- Ruby is brew's keg-only 4.x (`/opt/homebrew/opt/ruby/bin`, put first on PATH by `.shrc.darwin`); `/usr/bin/ruby`
  is 2.6 and too old for Jekyll. In a non-interactive shell, prefix `PATH=/opt/homebrew/opt/ruby/bin:$PATH`.
  Keep gems per project (`bundle config set --local path vendor/bundle`).
