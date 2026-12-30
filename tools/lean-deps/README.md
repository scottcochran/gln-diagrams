# lean-deps: which theorem uses which, from the solution export

These tools write `diagrams/src/lean-uses.json`, which T1 reads. They read the solution export Andrew Sutherland
publishes at <https://math.mit.edu/~drew/gln/>: every declaration the challenge's theorems depend on, in Lean's
ndjson export format. No Lean is built and no kernel is run: the tools read which constants the export's terms
mention.

The data lives outside the repository. `$D` below is that directory: 12.2 GB for the download, 14 GB of scratch
(`index/e.pack`, safe to delete afterwards), about 1.5 GB for the index kept. The pass over the export takes about
six minutes on a laptop with 24 GB of memory, the analysis three.

```sh
D=../gln-data; mkdir -p $D
curl -fL -o $D/Results-solution.ndjson.zst https://math.mit.edu/~drew/gln/exports/Results-solution.ndjson.zst
bash tools/lean-deps/run.sh $D ../gln
```

`run.sh` does, in order:

| Step | Tool | What |
|---|---|---|
| 1 | `shasum` | the sha256 of the download, and of the stream as it is unpacked |
| 2 | `refs.c` | one pass over the 99.7 GB stream: per declaration, the constants its type mentions and the constants its value mentions |
| 3 | `declared.py` | the names the gln sources declare, read as text, to tell the project's declarations from the library's |
| 4 | `meta.py` | stops unless both sha256 values, the line count and the count of declaration records are the ones the page states |
| 5 | `uses.py` | closures, the reach between the theorems of `Results`, what they share, the axioms under each |
| 6 | `dom.c`, `trace.py` | each theorem of `Results` followed down: distances, gates (dominators), a route, the files; writes `diagrams/src/lean-traces.json` (about eight minutes) |
| 7 | `gates.py` | for each gate of the chains: what its statement mentions, and what it takes to state it; for the first gates, every declaration of the project that takes, and the library's part by name; writes `diagrams/src/lean-gates.json` (under a minute) |

Then set `USES_SHA256`, `TRACE_SHA256` and `GATES_SHA256` in `diagrams/src/gln.py` to the hashes `run.sh` prints and regenerate.

The trace posters will then fail wherever a trace changed. `uv run python tools/lean-deps/record-traces.py`
rewrites their 29 modules to what the file now says; read the diff it makes, which is the list of what changed
under each theorem, before committing it.

T36 to T42 fail in the same way when a first gate's declarations or their text change;
`uv run python tools/lean-deps/record-readings.py` rewrites their seven modules, and its diff is read likewise.

The definitions (reference, closure, project, own) are in `uses.py`'s docstring; distance, gate, chain, route
and where in `trace.py`'s. They are what the legends and checks of T1 and T2
rest on: changing one changes what is checked.

## What this is not

- Not a check of the proofs. A kernel checks an export; this reads it.
- Not a cross-check. The riemann-diagrams method reads a second source, the project's build cache; gln publishes
  none, so there is one reading.
- The split between the project's and the library's declarations is by rule, from names read as text. `uses.py`
  stops if the rule marks a declaration private to a library module as the project's, which is the failure it can
  see.
