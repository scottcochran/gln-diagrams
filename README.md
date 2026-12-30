# gln-diagrams

Generated SVG posters of the Lean proofs in [constantterm/gln](https://github.com/constantterm/gln) and of the
independent check of them reported at <https://math.mit.edu/~drew/gln/> (Andrew V. Sutherland). The posters are read
from the repository at a pinned commit, from a pinned reading of that page, and (T1) from the solution export
that page publishes. The build fails when either no
longer says what a poster draws.

**No Lean was built or elaborated.** A poster says what a statement is, as text, and what the page reports; it
does not say that anything is proved.

## The posters

| Poster | Shows |
|---|---|
| [R1](diagrams/R1-results-2026.12.30.svg) | The 29 theorems of `Results`: 5 that restate others with an arrow from each of the 8 restated, the other 16, each with its clause count and lines; the 8 checks and their verdicts |
| [R2](diagrams/R2-clauses-2026.12.30.svg) | Every clause of the 24 theorems that restate no other: 251 clauses, 237 linked to the line of `Challenge.lean` that declares the proposition named |
| [F1](diagrams/F1-checks-2026.12.30.svg) | The verification: build machine, export, check machine, the 8 checks (5 passed, 1 running, 2 no verdict at 2026-12-29 15:31 UTC), and 16 quantities the page states beside what the checkout gives |
| [F2](diagrams/F2-challenge-2026.12.30.svg) | The challenge: the 3,858 names of `comparator.json` by kind and namespace; the 37,779 lines and 5,230 declarations of `Challenge.lean` |
| [F3](diagrams/F3-library-2026.12.30.svg) | The library: 129,496 files and 18,164,368 lines in 15 directories, the matrix of 372,423 imports, and what `Results.All` reaches |
| [T1](diagrams/T1-uses-2026.12.30.svg) | Which theorem uses which, read from the 99.7 GB solution export: the declarations under each of the 29 theorems, how much of that each pair shares, the theorems reached from others, the project's theorems several proofs cite, the axioms |
| [T2](diagrams/T2-trace-2026.12.30.svg) | One proof traced, `ramanujan_selberg`: what it mentions, a shortest route of references to its largest gate, the chain of nine gates below, the declarations by distance (0 to 59), the directories they are declared in, and the first gate under each of the 29 theorems |

Each adapts to a light or dark colour scheme and links its names to the source at the pinned commit.

## Building

```sh
uv run python diagrams/gen-diagrams.py        # all; an exit of 1 with a NOTE means anchors moved: run it again
uv run python diagrams/gen-diagrams.py R1 F1  # some
```

It needs Python 3.12 or later, git, and a checkout of constantterm/gln beside this directory (`../gln`, or
`GLN_CHECKOUT`) at `GLN_COMMIT` (`diagrams/src/gln.py`). Standard library only.

`diagrams/README.md` says what is checked and by which rule each count is made, `diagrams/TEXT.md` which
sentences are whose, `PLAN.md` what is not done.

## Method

The method is that of the `proof-posters` plugin published by
[riemann-diagrams](https://github.com/scottcochran/riemann-diagrams): every fact read at build time, what a poster
expects recorded as literals and compared in both directions, the bytes deterministic. `proof-posters.toml` tells
the plugin's scripts where this repository's parts are.

## Licence

Code under Apache-2.0 (`LICENSE`), prose and posters under CC BY 4.0 (`LICENSE-DOCS`), as `NOTICE` divides them.
The Lean text the posters quote is constantterm/gln's, under its Apache-2.0 licence.
