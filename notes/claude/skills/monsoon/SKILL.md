---
name: monsoon
description: How to connect to Monsoon3 (the Met Office / NERC collaboration HPC) from Mark's Mac, run commands there, check his Rose/Cylc suites, and copy suites or files back - plus what may and may not be sent to Claude from Monsoon. Use whenever he mentions Monsoon, Monsoon3, the lander, login10 or another login node, MOSRS, a u-xxxxx suite on Monsoon, cylc or rose on Monsoon, or asks to sync something from there.
---

# Monsoon3

## Connecting (all in `~/.ssh/remote_config`, included by `~/.ssh/config`)

User `mark.muetzelfeldt.ext`. Everything goes through the lander, `monsoonlander1`
(`lander1.collab.sc.metoffice.gov.uk`), which needs an interactive login.

1. **Mark logs in to the lander himself first**, in a terminal: `ssh monsoonlander1`. That opens a shared
   connection (ControlMaster, socket `~/.ssh/controlmasters/mo_monsoonlander1:22`) that stays up about
   5.5 hours (`ControlPersist 20000`) after the last session through it closes. You can't do this step for him.
2. Then Claude can use, non-interactively:

| Host | Goes to |
|---|---|
| `monsoonhpc` | any login node (login01–12) |
| `login10` (any `loginNN`) | that login node, e.g. to reattach to his tmux there |
| `monsooncylc` | the Cylc server `cazccylc1` |

All three use `~/.ssh/id_ed25519_monsoon3` and jump through lander1. Check first:
`ssh -O check monsoonlander1`, then e.g. `ssh -o BatchMode=yes login10 'hostname'`. If the check fails, ask
Mark to log in to the lander. If logins hang, the shared connection has gone stale: `ssh -O exit
monsoonlander1` and ask him to log in again. `monsoonlander2` exists, but the other entries jump through
lander1. Shell setup on Monsoon is in cfg's `~/.shrc.monsoon.sh`. Met Office docs:
https://code.metoffice.gov.uk/doc/monsoon3/ssh.html.

## Suites

- His suite checkouts are in `~/roses` on Monsoon; installed workflows are in `~/cylc-run`. Workflows run on
  the Cylc server, so check running ones with `cylc scan` there (`monsooncylc`).
- Local copies on the Mac go in `~/projects/roses/<suite>/`, and notes in the ALOFT project's
  `monsoon3/README.md` (add a line when a suite is copied). Copy with
  `rsync -av monsooncylc:roses/<suite>/ ~/projects/roses/<suite>/` (macOS rsync is openrsync: keep the flags
  simple).
- Local Cylc/Rose versions are kept matching Monsoon3 (uv tool `cylc-flow` with Rose). `rose edit` on the Mac
  needs `DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib`.

## What may be sent to Claude (read this before reading anything there)

The Monsoon user agreement doesn't name AI tools, but its confidentiality and licence clauses cover what
Claude sends to Anthropic. Mark is the PI and is checking with the service desk. Until he says otherwise:

- **"Do not read" means do not read:** copy the files without opening, catting or grepping them.
- **Probably fine:** workflows Mark wrote himself, his own scripts, Cylc/Rose tooling (open source).
- **Ask first:** UM source code and Met Office-derived suites, Rose app configs and namelists, STASH (Crown
  copyright, licence terms); anything with other users' details, job logs, environment dumps, internal
  hostnames, queues or project codes; model output and data.
- Listing names, sizes and dates (`ls`, `svn info`) is fine for finding things.
