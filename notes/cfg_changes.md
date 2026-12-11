# cfg — change log

Notable changes to the dotfiles in cfg (the bare repo at `~/.cfg`, work tree `$HOME`), newest first: what changed,
why, and on which machine it was made. `G log` has every commit; this file adds the reasons and anything outside the
repo that goes with a change, e.g. a matching block in a machine's untracked `~/.ssh/config`.

Software installed on each machine is logged in computer_setup (`<machine>/changes.md`), not here.

## 2026-12-11 (lapsedpacifist)

**`.ssh/remote_config`: JASMIN transfer servers** (`cd9dba1`)
- Added `Host xfer-vm-0*.jasmin.ac.uk hpxfer*.jasmin.ac.uk` with `User mmuetz`. The JASMIN docs say to use these
  for rsync/scp, connected to directly without ProxyJump. `login.jasmin.ac.uk` is a hop only, and scratch is
  visible from sci servers, not xfer.
- Goes with an untracked block in lapsedpacifist's `~/.ssh/config` giving those hosts `IdentityFile
  ~/.ssh/id_rsa_jasmin`, `UseKeychain yes` and `AddKeysToAgent yes`. Other machines need their own block, or the
  key in their agent.
