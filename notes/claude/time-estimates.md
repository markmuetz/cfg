# Claude's time estimates for its own work: log

Read by Claude before giving an estimate (see the global CLAUDE.md). Add a new entry when Mark asks to log actual
against estimate. Moved here from the global CLAUDE.md on 18 Dec 2026.


Claude's estimates of how long Claude will take have run high, by a large and uncertain factor. Treat them as rough
until there are more data points.

- 14 Nov 2026, custom cloud ray marcher in UE 5.8 (pipeline + C++ + shader + perf tuning + docs): estimated 8–10 h,
  took 1 h 21 min (~7× over). Look tuning was still to do. Most of the real time went on tool and editor quirks
  (stale shader cache, a broken build cache, noisy GPU timings), not on writing code.
- 14 Nov 2026, same project, round 2 (precomputed shadows, timestep blending + C++ player, BC4, sea surface): estimated
  1.5–4 h, took 55 min (~2–4× over, even after the first correction).
- 14 Nov 2026, same project, round 3 (displaced sea mesh + GPU cost measurement): estimated 40–80 min, took ~27 min of
  work plus ~21 min blocked on an editor modal dialog Claude caused (48 min wall clock). Sinks: asset import quirks,
  thermal throttling making GPU timings noisy.
- 14 Nov 2026, same project, cut-away cloud slice (cloud analysis + shader + materials + C++ actor + editor restart): estimated
  30–90 min, took ~9 min (~3–10× over). The C++ build succeeded first time; no tool quirks this time.
- 14 Nov 2026, same project, cloud selection (labelling + meshes + shaders + C++ picking + editor restart): estimated
  30–90 min, took ~14 min (~2–6× over). Sinks: an OBJ-import ensure, and a mistake in Claude's own test script.
- 15 Nov 2026, litnav (new Python literature library, ~6k lines): design to M0–M6 (core, import, search index,
  citation graph, MCP server, web app, Claude Code plugin, CI on three OSes). Planned as a week's work; no time
  estimate given. Took ~50 min of active work, plus background waits (local embedding of 61k passages ~2 h,
  OpenAlex graph build).
- 15 Nov 2026, litnav M7 and fixes (eval, two summarize routes, discovery, themes, quick start, a settings
  question at init, a section-heading fix, an advisor review): took 14 min. The one part estimated beforehand,
  the init setting ("~15–30 min"), took ~2 min (~10× over).
- 15 Nov 2026, litnav round 3, ten items (migration script for the old reading data, freezing the old data
  repo, a theme-report run, a clean-install test, a CI matrix, the v0.1.0 tag and an announcement draft, a web
  Discovery tab and graph candidates, a quiz command, parallel summaries, a discuss command): estimated
  50–130 min, took ~10 min wall clock, with a 4-min model run in parallel (~5–13× over). Two of those items had
  been estimated earlier at 15–30 min each; each took ~1 min. Sinks that bit were small: a parse bug in
  the migration, a version-string mismatch at tagging.
- 15–16 Nov 2026, litnav architecture docs and full review: six documents with 14 Graphviz diagrams and PDFs
  (pandoc + xelatex), estimated 15–35 min, took ~8 min. Code review (~6.5k lines) with an advisor pass and
  16 fixes with regression tests, estimated 15–45 min, took ~16 min, plus ~2 min CI. That estimate was about
  right. Sinks: the PDF and diagram checks took about as long as writing, and a hung `cat` with no input
  cost ~2 min.
- 16 Nov 2026, litnav gap round (search over the user's own notes, with per-file sharing levels; project
  commands; draft versioning; import from Downloads; another session's skill placed; docs and PDFs):
  estimated 15–35 min (given at 12:42, six minutes in), took ~14 min (12:36–12:50), including a 2.5-min
  index and embedding run on the real library and ~3 min CI. Within the range, at its low end. Sinks
  that bit were small: a missing import, and a timing race in one test.
- 19 Nov 2026, cloud field, 3D cloud tracking in the evolving field (design doc; pipeline tracking by overlap with
  tests; a 3-min tracking run on 180 frames; shader label lookup; C++ reader, tracked selection, box and CPU
  picking; import of 360 volumes; PIE tests): estimated 30–90 min plus ~15 min processing, took 18.5 min wall
  clock (~2.5–6× over). Built first time; the tracking run overlapped the C++ work. No sinks bit.
- 19–20 Nov 2026, same project, blue screen outline for tracked clouds (shader + slice material, PIE test, GPU
  timing) plus a footprint bug fix and re-import: estimated 5–15 min (from the ~10-min cross-section change just
  before), took ~6 min of work plus a 3-min background rerun. Within the range, at its low end: the first estimate
  in this project not to run high.
- 20 Nov 2026, same project, smooth footprint (per-code signed distances blended between frames: pipeline + tests,
  3-min tracking rerun, shader, C++, re-import of 360 volumes, PIE captures): estimated 10–25 min (from the
  previous item), took 9 min. Just under the range: the estimate ran high again, but only slightly.
- 20 Nov 2026, same project, edge noise with a settings toggle (shader noise + flow map, material params, C++ row,
  build, GPU A/B, checks in both fields): estimated 15–40 min (from the footprint and cross-section items), took
  ~5 min (3–8× over). The estimate allowed for look tuning, which wasn't done; first-guess defaults looked fine.
- 20 Nov 2026, same project, blocky (voxel) mode (DDA march, translucent and solid modes, settings row, two C++
  builds, a precision bug that hid most clouds, checks in both fields): estimated 10–25 min for a simpler version,
  took ~8.5 min. Within the range (low end) despite doing more than estimated for.
- 20 Nov 2026, same project, full review round: a Fable advisor review in parallel; Claude's own review with editor
  A/B timings and work counts; 5 small fixes with rebuilds and PIE checks; plan update; UI visual language spec
  with two SVG mock-ups; three explainer documents with data figures, captures and PDFs (pandoc/xelatex):
  estimated 30–75 min (from the litnav review and docs items), took ~23 min wall clock (~1.3–3× over), with the
  advisor's ~13 min running in parallel. Sinks that bit were small: a test A/B left a material parameter changed
  (caught by checking all parameters against defaults), PDF layout fixes.
- 20 Nov 2026, cloud field, evening round: A–C shader perf items, a standalone GPU benchmark built to replace noisy
  PIE timing, D/E/F measured (D dropped, F = screen percentage), streaming fixes from an advisor review, section
  mock-ups, and the full Clear Sky UI (Slate painter, rail, flyout, handles, time bar, settings tabs, home, command
  layer). Estimated (made mid-way, for D–H) 3–5 h by Claude, 2.7–8 h by the Fable advisor. Took ~1 h 37 min for
  everything (19:08–20:45); the UI itself (G+H, estimated 1–2 h + 25–40 min) took ~23 min. Sinks: an editor crash
  from ending PIE, noisy PIE timings (fixed by the standalone benchmark), one Slate tint misunderstanding
  (white panels) caught by the first UI screenshot.
- 21 Nov 2026, cloud field, morning round:
  - Work done:
    - on-scene mark restyle;
    - UI mouse input, fades and time-bar notches;
    - pre-blend gate measured and dropped;
    - outline, TSR-in-motion and high-resolution benchmarks;
    - M6, L2 and L4 cleanups;
    - quality presets and a frame-rate controller, benchmarked;
    - research-flight logger (C++, reads the `.cfvol` files);
    - debrief screen generator (Sonnet agent) and a greybox debrief room with a 1:5000 miniature;
    - docs.
  - Estimated 1.5–3 h by Claude and 1 h 20 – 2 h 45 by the Fable advisor. Took 1 h 16 min (09:31–10:47),
    about 1.1–2.4× over, with two Sonnet agents in parallel.
  - Sinks:
    - a standalone run hung 14 min on exit (DDC maintenance after a shader recompile); now runs are killed once
      "CFBENCH done" appears;
    - a game window larger than the screen silently falls back to 1280×720;
    - four rebuilds of the debrief level, for the plane orientation, a level that couldn't be replaced while open,
      and the physical-camera manual exposure.
- 21 Nov 2026, cloud field, late morning (~10:55–11:45, ~50 min): pre-blend compute pass behind a toggle (benchmarked,
  one wrap bug found by image RMSE), autopilot to the selected cloud, collapsible cloud card, Ka-band radar doc +
  cockpit screen (added mid-round, no estimate), Mac installer (.dmg, 3.9 GB), experimental iPad app (Sonnet agent,
  ~5 min, in parallel). Estimated (excluding the radar) 85–245 min by Claude, 70–185 min by the Fable advisor;
  took ~50 min including the radar (~2–5× over). Sinks: a stale Shipping build cache, the cook missing maps
  opened by name, a stale `-archive` copy; Shipping has no log and no bench, so the installer is unverified visually.
- Pattern for code-only work in a repo with fast tests and no GUI or editor in the loop: a feature takes
  1–3 min and a ten-item list ~10 min. Estimates made by picturing a human doing the task run ~10× high.
  Time goes on waits (model runs, CI, downloads, background indexing), so estimate those instead.
- Corrections have not closed the gap: every estimate above ran high, even those made with the earlier data points in
  view. Applying a speedup factor to a from-scratch guess is not enough.
- How to estimate: start from the actual time of the closest past task in the list above, not from a fresh guess
  at the work. Adjust for size, then add time for the specific risks you can name (an editor dialog, a failed
  build, import quirks, waiting on data or access). Do not pad for code-writing time. Example: the cloud selection
  feature after the 9-min cut-away slice → about 10–30 min, up to an hour only if a named sink bites. Second
  example: a new CLI command with tests in a Python repo → 1–5 min, plus any CI or model-run wait.
- When giving an estimate, say it is uncertain, give a range, and say which past task it is based on and which
  sinks it allows for. Log actual against estimate when asked, and add the result to the list above.
