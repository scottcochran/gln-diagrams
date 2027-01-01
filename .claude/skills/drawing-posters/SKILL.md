---
name: drawing-posters
description: "Adds a poster to gln-diagrams or reworks one, applying proof-posters:recording-expectations with this repository's library: the diagrams/src/d_<id>_<slug>.py module and its recorded expectations, the gln.py sources and text rules, the link registry, the set built and deterministic, a look in both themes, and every doc that lists posters or checks. Use when asked for a new poster or to change a poster's layout, wording or cards. Not for moving a pin or re-reading Sutherland's page (proof-posters:moving-pins)."
---

# Drawing posters

Specific to this repository. The method is the plugin's `proof-posters:recording-expectations`; read it first. The
shared rules are in `CLAUDE.md`.

## Before writing

- Read `PLAN.md`, "Not done": a poster that needs the declaration graph or tactic counts needs a new derived file
  first, built by a tool under `tools/` and pinned by hash in `gln.py`.
- Pick the id: R is a reading of the theorems, F another frame, T a trace. The file is
  `diagrams/src/d_<id lowercase>_<slug>.py`; the output is `<ID>-<slug>-<date>.svg`.
- Start from the nearest module: cards and arrows `d_r1_results.py`; a column layout of quoted rows
  `d_r2_clauses.py`; stages, check cards and a comparison table `d_f1_checks.py`; bars and tables
  `d_f2_challenge.py`; a matrix `d_f3_library.py`; rows with bars beside a matrix, from the export, `d_t1_uses.py`; declarations quoted whole beside a chain of boxes and a table of the theorems, `d_t56_reach.py`; a chain of boxes and a bar chart,
  `tracing.py` (shared by the 29 trace posters; change it there, not in their modules); aligned rows with strips and a matrix, then columns of
  boxes, `d_t31_traces.py`; statements quoted from library files (`gln.read_decl`), `d_t32_gates.py`; declarations opened and what a
  statement mentions (`gln.load_gates`, `gln.read_block`, `gating.py`), `d_t33_written.py`, `d_t34_chains.py`; an outline in columns, `d_t35_stated.py`; whole declarations quoted in two columns,
  a count matrix and owners with what
  each makes (`gln.field_line`, `gln.find_instance`), `d_t43_made.py`; the library's sources placed and its doc comments quoted (`gln.load_library`, `gln.library_url`), `d_t53_library.py`; text set beside the export's
  `mentions`, `d_t44_export.py`; Lean lines beside hand-written
  readings that are tied to them (`READING`), `d_t45_reading.py`, and for a whole gate `interpreting.py` (shared by T46 to T51: change the checks and the drawing there, the readings in the modules; a declaration read on another poster goes in `READ_IN`; a reading written or changed needs a second reading recorded by `tools/check-readings.py` before the build passes, and T52's `COUNTS` then change); `reading.py` (shared by T36 to T42; change it there, and rewrite their modules only with
  `tools/lean-deps/record-readings.py` after a deliberate rebuild).
- A character the embedded fonts lack is a WARNING: add it to `WANT` in `tools/build-fonts.py` and rebuild
  (its docstring says how); every poster's bytes change.

## The module

- Expose `ID`, `SLUG`, `build() -> Canvas`. The generator finds it.
- Get everything from `gln.load()`: `g.theorems` (name, file, lines, statement, clauses, heads, parts, cites),
  `g.challenge`, `g.names`, `g.comparator`, `g.tree`, `g.page`; and `gln.load_uses(g)` for what the export says
  (closures, reach, shared citations, axioms), with `gln.load_crosscheck(g, u)` for the other program's reading of the export laid
  beside it (T1's band 5), and `gln.load_reach(g, u)` for reach to the three named declarations (T56).
- A new way of reading Lean text is a rule: write it in `gln.py` with its limits, add it to
  `diagrams/README.md`, and say on the poster that it is text, not Lean.
- Record expectations as module-level literals under a name in `[build].expected_names` of
  `proof-posters.toml` (add the name there if new), and compare both ways in a `check()` that raises `ValueError`
  with both values and what to re-read.
- Anchors: `gln.anchored(c, name, x, y, w, h, accent)` opens a group with its halo; close it with
  `c.add('</g>')`. A code run equal to an anchor links on its own. Source links: `gln.at(path, line)`.
- A sentence that paraphrases the page goes in an amber or grey card and is listed in `diagrams/TEXT.md`.

## Build and look

```sh
uv run python diagrams/gen-diagrams.py <ID>     # exit 1 with NOTE: run again
uv run python diagrams/gen-diagrams.py
P=../riemann-diagrams/plugins/proof-posters/skills   # or the installed plugin
uv run python $P/recording-expectations/scripts/check-expectations.py
uv run python $P/linking-posters/scripts/check-links.py
uv run python $P/moving-pins/scripts/determinism.py
```

Look at it in both themes with headless Chrome at full width. Dark is the system's; for light, render a copy with
`data-theme="light"` on the `<svg>` element. Read a card's text, the arrows' ends, the legend against what is
drawn.

## The docs a poster touches

`README.md` (the poster table and its counts), `diagrams/README.md` (the rules, "What must match", "What is not
checked"), `diagrams/TEXT.md` (interpretations and guards), `PLAN.md`.
