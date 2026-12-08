Claude Code: global CLAUDE.md, pixi and gh
==========================================

What was done on JASMIN (Sept 2026), to repeat on each other machine.


1. pixi on PATH (arrives with cfg)
----------------------------------

`.shrc.common` prepends `~/.pixi/bin` to PATH if the directory exists, so
nothing to do beyond updating cfg (`cfg-install`) and starting a new shell.

If pixi itself is missing:

    curl -fsSL https://pixi.sh/install.sh | sh

(The installer offers to edit `.bashrc` -- decline; `.shrc.common` already
handles PATH. On JASMIN, point the cache at scratch in
`~/.config/pixi/config.toml`: `[cache] root = "/work/scratch-nopw2/mmuetz/pixi-cache"`.)


2. gh (GitHub CLI) via pixi global
----------------------------------

    pixi global install gh
    gh auth status            # already logged in? (token in ~/.config/gh/hosts.yml)
    gh auth login             # if not

`~/.gitconfig` uses `gh auth git-credential` as the credential helper for
https://github.com, so `git push` fails with "could not read Username" if
`gh` is not on PATH -- that was the symptom on JASMIN.


3. Global CLAUDE.md (not tracked in place -- copy it)
-----------------------------------------------------

The canonical copy is `notes/claude/CLAUDE.md` (this directory). It tells
Claude how to drive `cfg` (bare repo, run from `$HOME`, `add -f`, public
repo), where shell config goes, and about pixi/gh.

    mkdir -p ~/.claude
    cp ~/notes/claude/CLAUDE.md ~/.claude/CLAUDE.md

If you edit `~/.claude/CLAUDE.md` on a machine, copy it back here and commit
it with cfg (`cfg add -f notes/claude/CLAUDE.md` the first time only; it is
tracked after that). Or symlink instead of copying so there is only one file:

    ln -sf ~/notes/claude/CLAUDE.md ~/.claude/CLAUDE.md


4. Two accounts: work (University Team) and personal
-----------------------------------------------------

Each account gets its own config dir, selected by `CLAUDE_CONFIG_DIR`
(aliases in `.shrc.common`):

    claude-work   # CLAUDE_CONFIG_DIR=~/.claude-work  -> University Team account
    claude-home   # no CLAUDE_CONFIG_DIR -> default ~/.claude (personal account)

With `CLAUDE_CONFIG_DIR` set, Claude Code keeps everything in that dir,
including its own `.claude.json` (not `~/.claude.json`), and on macOS uses a
separate keychain entry. So each dir needs its own `/login`, once. That is why
the personal side is "no variable" rather than a `~/.claude-personal` symlink to
`~/.claude`: a symlink would still count as a new config and need a new login.

Machines that only ever run the work account (JASMIN) don't need any of this:
plain `claude` with the default `~/.claude`, logged in with the work account
(`/logout`, `/login`, `/status`). The aliases are for machines with both
accounts (lapsedpacifist).

Setting up `~/.claude-work` on a machine (done on lapsedpacifist, 8 Dec 2026):

    mkdir -p ~/.claude-work/skills
    cp ~/notes/claude/CLAUDE.md ~/.claude-work/CLAUDE.md   # or copy ~/.claude's
    cp ~/.claude/settings.json ~/.claude-work/              # check hook paths
    cp -R ~/.claude/skills/<name> ~/.claude-work/skills/     # per skill
    # optional: per-project memory, ~/.claude/projects/*/memory
    CLAUDE_CONFIG_DIR=~/.claude-work claude   # then /login, /status

Checks:
- Project `.claude/` and `CLAUDE.md` in a repo are shared by both accounts.
- IDE plugins (PyCharm) launch `claude` directly: start the IDE from a shell
  with `CLAUDE_CONFIG_DIR` set, or set it in the IDE's terminal environment.
- The two dirs drift: a skill or CLAUDE.md edit in one is not in the other.
