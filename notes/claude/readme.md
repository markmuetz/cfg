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


3. Global CLAUDE.md, skills and the cfg check (symlinked from cfg)
-------------------------------------------------------------------

The canonical files are in this directory and tracked by cfg:

- `CLAUDE.md`: the global instructions.
- `skills/<name>/`: shared skills.
- `time-estimates.md`: the log the CLAUDE.md estimates section points to.
- `~/bin/cfg-check`: reports when cfg is dirty, unpushed or behind GitHub.

On each machine, for each Claude config dir (`~/.claude`, plus `~/.claude-work` on lapsedpacifist):

    ln -sfn ../notes/claude/CLAUDE.md ~/.claude/CLAUDE.md
    for s in ~/notes/claude/skills/*/; do s=$(basename "$s"); ln -sfn "../../notes/claude/skills/$s" ~/.claude/skills/$s; done

and add the SessionStart hook to that dir's `settings.json`:

    "hooks": { "SessionStart": [ { "hooks": [ { "type": "command",
        "command": "$HOME/bin/cfg-check --hook 2>/dev/null || true", "timeout": 15 } ] } ] }

Edits made through any of the symlinks change the tracked file: commit and push them with cfg, then pull on
the other machines (`cfg-install` or `cfg merge --ff-only origin/main`). Set up this way on lapsedpacifist and
JASMIN on 18 Dec 2026. Other skills (`globus`, `rsync-to-jasmin`, ...) are still separate copies per machine.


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
