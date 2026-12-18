---
name: latex-papers
description: Mark's way of working on LaTeX papers kept in git repos under ~/Writeups - building, diff PDFs, syncing with an Overleaf project through Dropbox, and responding to reviewers in rounds. Use when working in a paper repo, or when he asks to sync with Overleaf, import co-authors' edits, make a latexdiff, write a response to reviewers, prepare a resubmission round, or set any of this up for a new paper.
---

# LaTeX papers

The local git repo is the record (Overleaf keeps no git history). Two worked examples to copy from:

- `~/Writeups/KASBEX_ESSD`: Overleaf sync through Dropbox (`overleaf.sh` + `Makefile`, full procedure in its
  `CLAUDE.md`).
- `~/Writeups/MCSP_stoch_trigger_ensemble`: reviewer response rounds and diff PDFs (`Makefile`, `scripts/`).

Read the repo's own `CLAUDE.md` first: per-paper rules win over this skill.

## General

- Build with latexmk into `_build/` (`latexmk -pdf -interaction=nonstopmode -outdir=_build main.tex`), and
  report undefined citations and references after each build.
- **Commit after each piece of work**, so every change can be diffed.
- Mark text Claude wrote or changed so co-authors can check it, if the paper has macros for it (KASBEX:
  `\claudefix{}` for changed text, `\claude{}` for notes to authors).
- `references.bib` may be hand-maintained (MCSP): don't regenerate it from a library tool, as that loses
  sentence-case titles and protected acronyms.

## Overleaf through Dropbox

Overleaf projects sync to `~/Library/CloudStorage/Dropbox/Apps/Overleaf/<project>`. Copying into that folder
changes what co-authors see, so:

- **Only sync when Mark asks**, and show him what will change first.
- Before syncing out, check nobody has edited Overleaf since the last sync point (the latest `overleaf-*` git
  tag). If they have, import their edits on a branch (`overleaf-incoming`) and merge first. Never overwrite
  them.
- Copy only the paper's own files (`.tex`, `.bib`, figures). Never repo-only files (`CLAUDE.md`, notes,
  scripts, `Makefile`, `.git`, build output). Never delete from Overleaf without asking.
- Verify the copy, then tag `overleaf-sync-YYYYMMDD`. If Overleaf doesn't update, check Dropbox's sync status.
- **New paper:** copy `overleaf.sh` and the sync targets of the `Makefile` from KASBEX_ESSD, set `OVERLEAF`,
  `SYNC_TOP`, `SYNC_DIRS` and `REPO_ONLY`, import the current Overleaf state as the first commit and tag it
  `overleaf-import`, and write the paper's sync rules into its `CLAUDE.md`.

## Responding to reviewers

- One response file per round (`<name>_response1.tex`, `_response2.tex`): reviewer comments verbatim,
  replies in `\response{}` (blue), `\todo{}` for open points. Reuse the previous round's preamble.
- Diff PDF of the manuscript against the version last submitted (a git tag or commit), with latexdiff. Cite
  commands can break latexdiff: MCSP protects them with `scripts/protect_cites.py` and
  `scripts/restore_cites.py`.
- A `roundN` Makefile target that builds the manuscript, supplement and response, and bundles the files for
  submission, saves redoing it by hand.
- Check numbers and claims in replies against the code or data (see the `paper-code-check` skill), and keep
  the reply and the manuscript change consistent.
