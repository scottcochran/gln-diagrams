# gln-diagrams

Generated SVG posters of the Lean proofs in constantterm/gln and of the independent check reported at
https://math.mit.edu/~drew/gln/. `README.md` lists the posters, `diagrams/README.md` what is checked, `PLAN.md`
what is decided and not done.

## Rules every change keeps

1. Every fact drawn is read at build time from the gln checkout at `GLN_COMMIT` or from one of the two pinned
   derived files (`diagrams/src/gln-tree.json`, `diagrams/src/sutherland.json`, `diagrams/src/lean-uses.json`,
   `diagrams/src/lean-traces.json`, `diagrams/src/lean-gates.json`, `diagrams/src/readings-checked.json`, `diagrams/src/lean-library.json`, `diagrams/src/lean-tactics.json`, `diagrams/src/lean-depth.json`, `diagrams/src/page-record.json`, `diagrams/src/lean-crosscheck.json`, `diagrams/src/lean-reach.json`). A poster's own words are marked as
   its own.
2. Each poster records what it expects as module-level literals and the build compares both ways. A source change
   is a failing check, never a silent redraw.
3. The pins are in `diagrams/src/gln.py`: `GLN_COMMIT`, `CHECKED_COMMIT`, `CHANGED_SINCE_CHECKED`, `TREE_SHA256`,
   `PAGE_SHA256`, `USES_SHA256`, `TRACE_SHA256`, `GATES_SHA256`, `READINGS_SHA256`, `LIBRARY_SHA256`, `TACTICS_SHA256`, `DEPTH_SHA256`, `RECORD_SHA256`, `CROSSCHECK_SHA256`, `REACH_SHA256`, `MATHLIB_COMMIT`, `BATTERIES_COMMIT`,
   `LEAN_COMMIT`. Moving one is deliberate.
4. The output is byte-deterministic.
5. No Lean is built. What is read from Lean files is read as text by a rule written down in `gln.py` and
   `diagrams/README.md`, and the poster says so.
6. Standard library only, Python 3.12+.

And:

- **Never loosen a check.** Fix a failure by recording what the source now says.
- **The page changes.** Sutherland's page is updated as its checks end. `python3 tools/read-page.py` reports a
  difference; `--update` records it and stops the build until F1 and R1's band 3 are re-read and `PAGE_SHA256`,
  `VERDICTS`, `AGREEMENT` are brought up to date. The record the page links is read after it:
  `python3 tools/read-record.py --fetch DIR` into a new folder outside the tree, then `--dir DIR --update`,
  `RECORD_SHA256`, and F4 re-read. The build stops while `page-record.json` is of another state of the page.
- Quote the page sparingly: facts and tool messages, not its prose.
- Run with `uv run python diagrams/gen-diagrams.py`. Any WARNING or ERROR is a failure. An exit of 1 with a NOTE
  means anchors moved: run it again.
- Stage files by name. Keep notes out of the tree.

## Skills

The method is the `proof-posters` plugin of riemann-diagrams (`.claude/settings.json` enables it; its scripts read
`proof-posters.toml`). The poster recipe for this repository is `.claude/skills/drawing-posters/`.

| Skill | When |
|---|---|
| `proof-posters:moving-pins` | gln has new commits, or a pin or hash fails |
| `proof-posters:recording-expectations` | the method for any poster |
| `proof-posters:linking-posters` | a link lands on nothing; `check-links.py` |
| `proof-posters:extracting-lean-deps` | the method behind `tools/lean-deps` (its README is the runbook): rebuilding `lean-uses.json` from the 12.2 GB export |
| `proof-posters:reading-tactics` | the method behind `tools/lean-tactics` (its README is the runbook): rebuilding `lean-tactics.json` for T54 |
| `drawing-posters` | a poster is added or reworked |

The trace posters T2 to T30 share `diagrams/src/tracing.py`; each has a module of recorded expectations written
by `tools/lean-deps/record-traces.py`, which is run only after `lean-traces.json` is rebuilt on purpose. T36 to T42 share `diagrams/src/reading.py` in the
same way, with `tools/lean-deps/record-readings.py` and `lean-gates.json`. T46 to T51 share `diagrams/src/interpreting.py`; their
readings are written by hand, and a change of the text a reading is beside means re-reading it, not re-recording
the hash alone. A reading written or changed has no second reading in `readings-checked.json` and stops the
build: have it read again (`tools/check-readings.py dump`, a reader that has not seen it, then `record`), and
re-read T52.
