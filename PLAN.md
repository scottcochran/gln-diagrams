# Plan

## Done (2026-12-30)

Five posters, drawn from constantterm/gln at `9924a353b78b` and from the page as updated 2026-12-30 15:40 UTC:
R1 results, R2 clauses, F1 checks, F2 challenge, F3 library. The build checks 25 recorded expectations under 20
names. `check-expectations.py`, `check-links.py` (435 links) and `determinism.py` (two rounds) pass. Nothing is
committed or released.

## Done (2026-12-30, later)

T1, which theorem uses which. The 12.2 GB export was downloaded (both sha256 values, 1,714,615,667 lines and
2,314,919 declaration records as the page states) and read by `tools/lean-deps` into `diagrams/src/lean-uses.json`,
pinned by `USES_SHA256`. Six posters, 33 recorded expectations under 27 names, 528 links.

## Done (2026-12-30, T2)

T2, one proof traced: `ramanujan_selberg` through the 1,796,313 declarations under it, from
`diagrams/src/lean-trace.json` (`tools/lean-deps/trace.py` and `dom.c`), pinned by `TRACE_SHA256`. Seven posters.

## Done (2026-12-30, T3 to T30)

A trace of every theorem of `Results`: `tools/lean-deps/trace.py` now traces all 29 into
`diagrams/src/lean-traces.json`, and each theorem has a poster (T2 stays `ramanujan_selberg`; T3 to T30 follow
`comparator.json`'s order) drawn by `diagrams/src/tracing.py` from a module that records what its trace says.
35 posters.

## Done (2026-12-30, T31)

T31, the traces side by side: one row per theorem and the six chains of gates, each drawn once. 23 theorems end
in the same nine gates; `arthurForm` and `genericTempered` share 23; four chains belong to one theorem each.
36 posters.

## Done (2026-12-30, T32)

T32, what the gates say: the nine shared gates and the six other first gates, quoted from their files at the pin
by a new rule for reading a declaration's statement. 37 posters.

## Done (2026-12-30, T33 and T34)

T33, what the gates are written in, and T34, the other five chains gate by gate. Both rest on a new derived file,
`diagrams/src/lean-gates.json` (`tools/lean-deps/gates.py`, pinned by `GATES_SHA256`): what each gate's statement
mentions and what it takes to state it. The fonts were rebuilt with five more characters. 39 posters.

## Done (2026-12-30, T35)

T35, below the first step: the 1,098 declarations of the project needed to state the seven first gates, as
outlines from a `tree` added to `lean-gates.json` (`GATES_SHA256` moved; what T33 and T34 read is unchanged).
40 posters.

## Done (2026-12-30, T36 to T42)

The definitions read: one poster for each first gate, quoting in full the declarations of the project it is
stated in (455 quoted over the seven, 424 different ones, 1,660 lines) and counting the library's part by name. `reading.py` draws them from
modules `tools/lean-deps/record-readings.py` writes; `lean-gates.json` gained the library's part for the first
gates (`GATES_SHA256` moved; what T33 to T35 read is unchanged). The fonts gained thirteen more characters.
47 posters.

## Done (2026-12-30, T43)

T43, the declarations with no line of their own: all 643 under the first gates put under what makes them by
rules on names and text (126 fields and constructors and 15 ways to a parent on a line, 269 proofs and 20
auxiliaries under a declaration, 208 instances Lean named and what is under them, 5 made for a type). 48 posters.

## Done (2026-12-30, T43 reworked)

The instances not found: the rule for an instance Lean named now writes notation out, lets the namespace's own
name drop anywhere, and falls back to words in order. T43 finds 40 of the 41 (33 exactly, 7 in order); it found 25.

## Done (2026-12-30, T44)

T44, what the export says of them: `lean-gates.json` now records what each declaration under a first gate
mentions in its own type (`GATES_SHA256` moved; what T33 to T43 read is unchanged). The export bears out all 40
instance lines T43 finds and finds the 41st; of 269 generated proofs, 77 mention the library alone, 31 only what
their owner's text names, 161 more than that. 49 posters.

## Done (2026-12-30, T45)

T45, one statement interpreted: each line of the three declarations `PCurvatureTheory.Grothendieck` is stated in,
beside the poster's own reading; what `higher` computes; the statement beside the conjecture it is named for.
50 posters.

## Done (2026-12-30, T46 to T51)

T46 to T51, the other six statements interpreted: every line of the 452 declarations the other six first gates
are stated in (1,649 lines) beside the poster's own reading, 683 readings; 31 declarations two gates share are
read once and named on the other poster (`READ_IN`). `interpreting.py` checks each reading against its lines.
T45's third band now names the poster each gate is read on. 56 posters.

## Done (2026-12-30, T52)

T52, the readings read a second time: a language model that had not seen them read each of the 712 readings and
cards of T45 to T51 against its lines (`tools/check-readings.py`, `readings-checked.json`, `READINGS_SHA256`).
It agreed with 688 as written; 24 were rewritten (7 it found wrong, 17 leaving something out) and agreed with
then. Its note is under each of the 24 on its poster. A reading changed afterwards has no answer and stops the
build. 57 posters.

## Done (2026-12-30, T53)

T53, the library read: the sources of the ten packages the checkout pins were fetched at those revisions and read
as text (`tools/lean-deps/library.py`, `lean-library.json`, `LIBRARY_SHA256`). Of the 41,126 declarations of the
library under the seven first gates, 39,811 are placed in a file; the statements are written mostly in
`Mathlib/Algebra`. 432 definitions the project's text refers to directly are drawn with the first sentence of the
library's doc comment, and a name of the library on T45 to T51 links to it. Mathlib's tag `v4.34.1` was the pinned
revision when the file was made, which F1 now says. The fonts gained one character. 58 posters.

## Done (2026-12-30, v0.1.0)

The page re-read at 2026-12-30 15:40 UTC (6 of 8 checks passed, 2 no verdict; comparator passed on a second run
with an allocator variable added to its sandbox), F1 and R1's band 3 brought up to date, and the first release.
**v0.1.0**: signed tag on `475ff292c4fd`, release run 52890002178 (tag, regenerate, release, pages build and
deploy all passed), 58 posters with `SHA256SUMS` and `pins.json`. `verify-release.py v0.1.0`: the 58 assets match
the tree at the tag, `pins.json` names the tag, and <https://scottcochran.github.io/gln-diagrams/> serves it, a
poster as `image/svg+xml`.

## Done (2026-12-30, T54)

T54, the tactics: `proof-posters:reading-tactics` run over every Lean file of the checkout
(`tools/lean-tactics/tactics.py`, `lean-tactics.json`, `TACTICS_SHA256`). 11,905,091 steps in 997,015 declarations
with a `by`; all but 44,713 in one of 13 families. 152 tactic words are the project's own, 29,129 steps. No
`sorry`, `admit` or `native_decide` is written as a step; the 516 `sorry` tokens are all in `Challenge.lean`; four
`exact?` are left in as the last arm of a `first`. Where each word is declared is read from the library at the
revisions T53 reads. Two declarations were counted by eye. 59 posters.

## Done (2026-12-30, T55)

T55, depth as geometry, after riemann-diagrams' F6: one wheel for the union of the 29 theorems
(`tools/lean-deps/depth.py`, `lean-depth.json`, `DEPTH_SHA256`). 2,349,684 declarations lie under the theorems, at
most 48 references from the nearest, the most at 12; a cell is a ring and a directory, shaded by its count. The
145 names on the traces' routes and chains are dots, and the 29 paths are traced. `lean-traces.json` was not
rebuilt. 60 posters.

Later (2026-12-31): a dot opens its row in the table of dots and a sector's name on the rim opens its row in the
table of sectors, each row framed when opened (`Canvas.table` takes a row's `anchor`).

## Done (2026-12-30, v0.2.1)

**v0.2.1**: signed tag on `5dbc14dd4c04`, release run 52899147988 (tag, regenerate, release, pages build and deploy
all passed), 60 posters with `SHA256SUMS` and `pins.json`. `verify-release.py v0.2.1`: the 60 assets match the tree
at the tag, `pins.json` names the tag, and the site serves it. The tag **v0.2.0** (on `949d6f75b316`) has no
release: its run 52898404966 regenerated the posters and then failed writing the notes, since
`tools/release-notes.py` had no line for the two new derived files. The tag is left as it is; the posters workflow
now runs the release tools on every push.

## Done (2026-12-31, F4)

F4, the page's record (`tools/read-record.py`, `page-record.json`, `RECORD_SHA256`): the 51 files the page links,
all but the 12.2 GB solution export, fetched while the page was at its state of 2026-12-30 15:40 UTC and read by
rule. The run on one time axis; the 12 logs beside the page's rows; 36 quantities the page states, 35 the same in
the record and one (what con-ron accepted on a prefix) not in the files linked; 13 quantities the same as this
repository's own readings, among them the export's hashes, its 2,314,919 declarations and the 516 `sorry` of the
challenge. Inside the record: two scripts do not hash to the operator's list, `run.conf` and the operator's log
give one machine two types, and a second check machine has no file linked. 61 posters.

## Done (2026-12-31, v0.3.0)

**v0.3.0**: signed tag on `0643f2e18216`, release run 52917728751 (tag, regenerate, release, pages build and deploy
all passed), 61 posters with `SHA256SUMS` and `pins.json`. `verify-release.py v0.3.0`: the 61 assets match the tree
at the tag, `pins.json` names the tag, and the site serves it.

## Done (2026-12-31, T1's band 5)

A second reading of the export, recorded (`tools/lean-deps/crosscheck.py`, `lean-crosscheck.json`,
`CROSSCHECK_SHA256`): the dependency graph that leenathomas01/gln-proof-forensics publishes with its release v0.1.0,
made by a program of its own from the same export at the same commit of gln, laid beside the index T1 reads. The
same 2,375,809 names in the same 2,314,919 nodes (a node is a declaration line: an inductive type with its
constructors and recursors), and the same 176,094,163 references as pairs of nodes; the same statement references
and axioms. Their rule for what lies under a theorem takes a node whole, ours goes declaration by declaration: by
theirs, 25 theorems have up to 45 more nodes under them, 61 nodes in all, and counted their way from our references
all 29 figures are the ones their graph gives and their report prints. T1 gained band 5; its bands 1 to 4 and
`lean-uses.json` are unchanged. 61 posters still.

## Done (2026-12-31, v0.4.0)

**v0.4.0**: signed tag on `61435418e64c`, release run 53085306743 (tag, regenerate, release, pages build and deploy
all passed), 61 posters with `SHA256SUMS` and `pins.json`. `verify-release.py v0.4.0`: the 61 assets match the tree
at the tag, `pins.json` names the tag and `CROSSCHECK_SHA256`, and the site serves it.

## Done (2027-01-01, T56)

T56, reach (`tools/lean-deps/reach.py`, `lean-reach.json`, `REACH_SHA256`): from each theorem of `Results` to three
declarations the poster names, by our own index. `GaussianFoundations.Seed.claim` lies under 26 of the 29 theorems
and so does `Join.weilBound`; `Main.riemann`, whose statement takes no declaration of the project, under 25; three
theorems reach none. Under a theorem that reaches it, at most 2.33% of the declarations use the seed; for 22 of the
26 no declaration but the theorem is on every way to it, and for all 26 it is still reached with the other two taken
out. From `Main.riemann` there is one way: `Join.weilBound`, then `instFirstChargedBitModelsExist`, then the seed.
None of the three is needed to state a theorem. The three declarations and the eight definitions the seed is stated
in are quoted; nothing is read for meaning. T5 changes by one link (its `Main.riemann` opens T56). 62 posters.

The names come from gln-proof-forensics' report, which asks the same of its graph by node. Run by hand and not
drawn: counted by whole node from our references, 53,353 nodes use the seed and 19,781 the bound, the figures that
report prints, where by declaration 44,037 and 16,270 do; and the seed lies under the references of
`shtukas_definition`'s statement by whole node and not by declaration, which is how that report comes to say the
statement uses it. The two rules of T1's band 5 account for the differences seen.

## Done (2027-01-01, v0.5.0)

**v0.5.0**: signed tag on `897346e18c1b`, release run 53212708089 (tag, regenerate, release, pages build and deploy
all passed), 62 posters with `SHA256SUMS` and `pins.json`. `verify-release.py v0.5.0`: the 62 assets match the tree
at the tag, `pins.json` names the tag and `REACH_SHA256`, and the site serves it.

## Releases

A release is an annotated, signed `vMAJOR.MINOR.PATCH` tag on `main`, pushed by the custodian and never moved.
`.github/workflows/release.yml` regenerates the posters at the tag and compares them byte for byte
(`posters.yml`), writes `pins.json` (`tools/release-pins.py`) and `SHA256SUMS`, and publishes the SVGs as the
release's assets with notes (`tools/release-notes.py`); `pages.yml` then serves that release's posters as a Pages
site, under an index made from `README.md` (`tools/pages-index.py`). A published release is not edited: one found
wrong gets a successor tag. The numbers mean:

| Part | When it changes | What a reader of a cited poster has to do |
|---|---|---|
| MAJOR | The checks change: what a poster is verified against, or a derived file is replaced by one made another way (Lean built, a second reading of the export) | Re-read every poster: a count or an arrow may mean something else |
| MINOR | `GLN_COMMIT` or `CHECKED_COMMIT` moves, a derived file's hash moves, the page is re-read, a poster is added or removed, or a recorded expectation of `minor_names` changes | Re-read the posters the tag message names |
| PATCH | Layout, wording or library changes; every pin and every recorded expectation unchanged | Nothing: the same facts, drawn again |

Before 1.0, releases stay at `0.x`. Not in CI: the plugin's three checks (the plugin is not in this repository),
and a scheduled check that gln or the page has moved past the pins (`tools/read-page.py` is run by hand).

## Decided

- **The library is read at the revisions the checkout pins, outside the build.** Its sources are not in the gln
  checkout, so they are fetched once and read into a derived file, like the export. The build compares the
  revisions the file records with `lake-manifest.json`.

- **A second reading is recorded, not trusted.** What a second reader says of a reading is a derived file like
  the others: pinned, tied to the reading's words by a hash, drawn with the reader named. A reading the reader
  objects to is rewritten and put to it again, never left with the objection dropped.

- **A reading is the poster's, tied to its text.** An interpretation of Lean text is written by hand in the
  module (`READING`), marked as the poster's own, and guarded by the lines it reads, the Lean it quotes and the
  hash of the text: it cannot outlive the text, and the build does not say it is true.

- **What only Lean can say is asked of the export.** No Lean is built (rule 5), so a question the text cannot
  settle is put to the export's references, and the poster says that this is consistent with, not proof of.

- **To state is not to prove.** What it takes to state a gate follows types everywhere and values except those
  of theorems. The count is this repository's definition and the posters say so.

- **One module per trace, written by a tool.** `tools/lean-deps/record-traces.py` writes the 29 modules from
  the derived file. It is run only when that file is rebuilt on purpose, and its diff is read.

- **A trace is by gates.** With 1.5 million declarations under a theorem, the trace follows dominators of the
  reference graph: the declarations every chain of references must pass through.

- **The export is read, not checked.** `tools/lean-deps/refs.c` records which constants each declaration's terms
  mention; nothing is type-checked. The indexer summarises terms shared between declarations and keeps one word
  per expression, or the pass does not fit in 24 GB of memory.
- **Project or library, by rule.** A declaration is the project's if the sources declare its name or a prefix of
  it, if it is private to a project module, or if it refers to one that is.

- **Pins.** The checkout is at `9924a353b78b`, one commit after the `2e2c0bfdd88e` the page checks. The build
  requires that only `README.md` differs between them, so the posters read the tree the page built.
- **The page is a derived file, not a quotation.** `tools/read-page.py` extracts facts by patterns that must each
  match; the posters paraphrase. The page itself is not kept in the tree.
- **No map set.** gln is Apache-2.0, so there is no second set that quotes nothing.
- **Clause rule.** A clause is a leaf of `∧` through parentheses, `∀`/`∃` bodies and `→` conclusions. It gives the
  page's count for all 24 theorems the page counts, which is why it was chosen.

## Not done

- **The readings checked by a mathematician.** T52 records a second reading of T45 to T51 by a language model,
  the same model the readings were written with: it found 7 of 712 wrong and 17 leaving something out, and
  agrees with them as rewritten. It can share the first reading's mistakes. No one who knows the mathematics
  has read them. T50 and T51 read a setting that is the repository's own, where agreement is mostly about the
  form of a line. Names in the fields of structures (`IsAut`, `Irr.Generic` and others under T46; the words of
  `St_words` under T49) are not among the declarations it takes to state a gate, yet what the gate means
  depends on them: they are read as names, as the library's are.
- **The library's definitions read.** T53 places the library's declarations in its sources by name and quotes
  the first sentence of a doc comment. It does not read a definition of the library, and 1,315 of 41,126
  declarations are not placed: names made by macros or attributes other than `to_additive`, instances whose
  names the rule does not work out. Only Lean, or the export's own record of modules, which it does not have,
  says where a declaration is.
- **Lean built.** T44 reads the export a second way and stops there: that a line is an instance, and which
  words of an owner's text a `_proof_n` comes from, only Lean elaborating the sources can say. Rule 5 keeps that
  out of this repository.
- **The export read by Lean.** T1's band 5 lays our reading of the export beside another program's, and they
  agree; gln publishes no build cache, so neither is set beside what Lean itself says, as
  `proof-posters:extracting-lean-deps` asks. gln-proof-forensics reports comparing 828 declarations of its graph
  with Lean's own answer on modules it compiled; that is its report, not redone or drawn here, and rule 5 keeps
  Lean out of this repository. Both programs were written with the same language model. The gates (T2 to T30, by
  declaration) were not compared with that repository's bottlenecks (by node), and its question of where the
  text came from is not asked here.
- **Reach, further.** T56 asks about three declarations chosen by hand. Which declarations the most theorems
  reach, or which a theorem reaches by one way only, is not computed over the whole export; the seed's statement is
  quoted and not read, as the gates were before T45.
- **Tactics, further.** T54 counts words. The words in no family were read only from the top; no count was joined
  to the traces, whose gates are mostly term proofs; and which lemmas a tactic left in a proof term (a footprint in
  the export) was not read.
- **The page's record, further.** F4 reads the 51 files the page links. The record's folders on the server hold
  more that the page does not link: the inputs, the network state read back after each cut, the probes' output
  (which would settle the one row of F4 that is "not in the record"). The scripts are hashed, not traced. The
  companion procedure page is linked, not drawn.
- **What the statements mean.** No poster reads the 4,483 definitions of `Challenge.lean`. R2 links each clause to
  its declaration and stops there.
- **A later reading of the page.** The reading is of 2026-12-30 15:40 UTC, after comparator ended: 6 of 8 passed,
  2 gave no verdict. The page says checking the whole export with con-ron needs it split, which has not been done;
  if that changes, run `tools/read-page.py --update` and re-read F1 and R1.
