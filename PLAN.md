# Plan

## Done (2026-12-30)

Five posters, drawn from constantterm/gln at `9924a353b78b` and from the page as updated 2026-12-29 15:31 UTC:
R1 results, R2 clauses, F1 checks, F2 challenge, F3 library. The build checks 25 recorded expectations under 20
names. `check-expectations.py`, `check-links.py` (435 links) and `determinism.py` (two rounds) pass. Nothing is
committed or released.

## Decided

- **Pins.** The checkout is at `9924a353b78b`, one commit after the `2e2c0bfdd88e` the page checks. The build
  requires that only `README.md` differs between them, so the posters read the tree the page built.
- **The page is a derived file, not a quotation.** `tools/read-page.py` extracts facts by patterns that must each
  match; the posters paraphrase. The page itself is not kept in the tree.
- **No map set.** gln is Apache-2.0, so there is no second set that quotes nothing.
- **Clause rule.** A clause is a leaf of `∧` through parentheses, `∀`/`∃` bodies and `→` conclusions. It gives the
  page's count for all 24 theorems the page counts, which is why it was chosen.

## Not done

- **Which theorem uses which.** The posters have the file import graph only. The declaration graph needs the
  solution export (12.2 GB compressed, 99.7 GB, 2,314,919 declarations) and `proof-posters:extracting-lean-deps`.
  Until then no poster traces a proof.
- **Tactics.** `proof-posters:reading-tactics` over 18 million lines has not been run.
- **The page's record.** The logs, timelines and scripts the page links were not read; F1 rests on the page alone.
  The companion procedure page is linked, not drawn.
- **What the statements mean.** No poster reads the 4,483 definitions of `Challenge.lean`. R2 links each clause to
  its declaration and stops there.
- **A later reading of the page.** comparator was still running at the reading. When it ends, run
  `tools/read-page.py --update` and re-read F1 and R1.
- **CI, releases, a Pages site.** None set up.
