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
| 8 | `library.py` | not run by `run.sh`: for the first gates, where each declaration of the library is in the library's sources, and the doc comments of those the project refers to directly; writes `diagrams/src/lean-library.json` (under a minute, once the sources are fetched) |
| 9 | `depth.py` | not run by `run.sh`: every declaration under the theorems of `Results` by its distance from the nearest of them and by directory, and the same for the names on the traces' routes and chains; writes `diagrams/src/lean-depth.json` (a minute and a half) |
| 10 | `crosscheck.py` | not run by `run.sh`: the index beside the dependency graph that leenathomas01/gln-proof-forensics publishes with its release v0.1.0, a second program's reading of the same export: the names, the references as pairs of nodes, and what lies under each theorem by our rule and by theirs; writes `diagrams/src/lean-crosscheck.json` (about nine minutes, 12 GB of memory) |
| 11 | `reach.py` | not run by `run.sh`: for three named declarations (`GaussianFoundations.Seed.claim`, `Join.weilBound`, `Main.riemann`; its `TARGETS`), which theorems of `Results` reach each, how far away, how many declarations under a theorem use it, the gates on every way to it, whether it is still reached with the other two taken out, and what it takes to state it; writes `diagrams/src/lean-reach.json` (about fifteen minutes) |

Then set `USES_SHA256`, `TRACE_SHA256` and `GATES_SHA256` in `diagrams/src/gln.py` to the hashes `run.sh` prints and regenerate.

`library.py` needs the library's sources, which are not in the gln checkout. Fetch each package of the checkout's
`lake-manifest.json` at its `rev`, and Lean at the tag `lean-toolchain` names, into one directory (`git init NAME`,
`git fetch --depth 1 origin REV`, `git checkout FETCH_HEAD`, with NAME the package's name and `lean4` for Lean;
about 1 GB). Then

```sh
uv run --no-project --python 3.12 --with numpy python tools/lean-deps/library.py \
    DATA_DIR/index DATA_DIR/declared.txt ../gln DATA_DIR/lean-gates.json LIBDIR > diagrams/src/lean-library.json
```

`depth.py` needs only the index and `lean-traces.json`:

```sh
uv run --no-project --python 3.12 --with numpy python tools/lean-deps/depth.py \
    DATA_DIR/index DATA_DIR/declared.txt DATA_DIR/where.tsv ../gln DATA_DIR/meta.json \
    diagrams/src/lean-traces.json > diagrams/src/lean-depth.json
```

Set `DEPTH_SHA256` and re-read T55.

`crosscheck.py` needs the index and the other graph's archive, downloaded once into a folder outside the tree
(154 MB; the tool stops unless it hashes to the value that repository's `SHA256SUMS.txt` gives, and unless its
`PROVENANCE.txt` names our commit of gln and our export). It reads the archive's files itself, through `zstd`, and
runs nothing from it:

```sh
curl -fL -o ARCHIVE_DIR/gln-dependency-graph.tar \
    https://github.com/leenathomas01/gln-proof-forensics/releases/download/v0.1.0/gln-dependency-graph.tar
uv run --no-project --python 3.12 --with numpy python tools/lean-deps/crosscheck.py \
    DATA_DIR/index ../gln DATA_DIR/meta.json ARCHIVE_DIR/gln-dependency-graph.tar > diagrams/src/lean-crosscheck.json
```

`reach.py` takes trace.py's arguments:

```sh
uv run --no-project --python 3.12 --with numpy python tools/lean-deps/reach.py \
    DATA_DIR/index DATA_DIR/declared.txt DATA_DIR/where.tsv ../gln DATA_DIR/meta.json DATA_DIR/dom \
    > diagrams/src/lean-reach.json
```

Set `REACH_SHA256` and re-read T56. Its words (uses, chain, apart, to state) are in its docstring.

Set `CROSSCHECK_SHA256` and re-read T1's band 5. The words of its output (node, pair, whole) are in its docstring.

`library.py` stops if a checkout is at another revision than the manifest's. Set `LIBRARY_SHA256` (and `MATHLIB_COMMIT`,
`BATTERIES_COMMIT`, `LEAN_COMMIT` if the revisions moved) and re-read T53; a new character in a quoted doc comment
is a WARNING until the fonts have it.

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
- Not a cross-check against Lean. The riemann-diagrams method reads a second source, the project's build cache; gln
  publishes none. `crosscheck.py` lays our reading beside another program's reading of the same export, and the two
  hold the same references; both were written with the same language model, and neither asks Lean.
- The split between the project's and the library's declarations is by rule, from names read as text. `uses.py`
  stops if the rule marks a declaration private to a library module as the project's, which is the failure it can
  see.
