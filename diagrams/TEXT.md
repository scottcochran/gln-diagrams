# Whose words are on a poster

Every sentence is one of four kinds (proof-posters:recording-expectations, section 3).

| Kind | Here | How to tell |
|---|---|---|
| Quoted | theorem names, clause text (R2), the five lines of `new_file` (F2), two tool messages (`declined: …`, F1), the statements of 15 gates and the proof lines that name the next gate (T32), the declarations 8 gate statements mention (T33), the statements of 69 further gates (T34), the declarations the first gates are stated in, 424 different ones (T36 to T42) | in the code face, linked to the file at the pinned commit; cut with ` …` |
| Computed | every count, line number, hash, time, verdict, size | a template filled from the sources at build time |
| Framing | titles, legends, how-to-read notes, the caveat that no Lean was built | the poster's voice |
| Interpretation | see below | the poster's voice, in a grey or amber card, guarded |

## The interpretations, and what guards each

| Poster | Sentence | Guard |
|---|---|---|
| R1, band 3; F1, bands 1 and 2 | what the procedure is and what each check establishes: a paraphrase of the page | `PAGE_SHA256`: a new reading stops the build until re-read; `SAYS` must name exactly the page's checks |
| F1, band 3 | every Lean file is the one the page built | `CHANGED_SINCE_CHECKED` |
| F1, band 3 | the 5-line gap equals the page's count of removed lines; that this is the cause is marked as inference | `LINES_GAP`, compared with the page's `lines_removed` |
| F1 | comparator ran twice and the pass is of the second run, with an allocator variable added to its sandbox; no run without it gave a verdict, so with Lean's settings as they come the comparison's pass is `con-leche --compare` alone | `VERDICTS`, `RUNS` |
| F2 | what the theorems say is what the challenge file's definitions say | the file imports only Mathlib (checked) |
| F2 | `sorry` count and written names are close, not equal | a range check on the count |
| F3 | the whole library is below the solution module; it is the only file nothing imports | `UNREACHED`, `TOPS`, `TOTALS` |
| F3 | no directory stands alone; `ForMathlib` imports only itself | `N_SELF_CONTAINED`, a direct check |
| T1 | 18 theorems rest on one common body of the project; six stand apart | `CORE`, `SMALL`, bounds on the closures; marked as the poster's reading |
| T1 | the export and the sources agree on which theorem reaches which | `REACHES` compared with R1's reading |
| T1 | every theorem reached is mentioned by the proof itself, by no statement | a direct check |
| T1 | the axioms are the three `comparator.json` permits, under every theorem, none the project's | `AXIOMS` |
| T1, band 5 | the two readings hold the same names and the same references | a direct check on `lean-crosscheck.json`: nothing in one and not the other, the same order and kinds; `SECOND` |
| T1, band 5 | counted their way from this poster's references, every theorem gives the figure their graph gives and their report prints; neither count is wrong | `WHOLE`, and a direct check that the three figures are one; `N_ONLY_WHOLE` |
| T1, band 5 | the agreement is of two programs written with the same language model, not of unrelated authors; the gates are not compared | what their package says of its scripts, read by pattern and checked; the rest is a caveat |
| T56 | `Main.riemann` is stated in the library alone; its proof is one line citing `Join.weilBound`; the bound is stated for every number field and used at `ℚ`; the seed's statement is one name | the export's count of what it takes to state each (`USERS`, and a direct check that none is the project's); the digests of the three declarations (`TARGETS`); the bound one reference away (`FROM_RIEMANN`) |
| T56 | from `Main.riemann` every way to the seed passes through the two declarations between, and without `Join.weilBound` the seed is not reached | `FROM_RIEMANN` |
| T56 | the seed is shared by the wider proofs through several ways and is a gate only for `Main.riemann`; marked as the poster's reading | `WAYS`, `ONLY`, `USING`, and direct checks that it is still reached with the other two taken out and that all its direct users lie under each theorem that reaches it |
| T56 | none of the three is needed to state any theorem | a direct check on `lean-reach.json` |
| F1, band 3 | the export read for T1 is the one the page describes | `gln.load_uses` |
| T2 to T30 | a gate is where a part of the proof is concentrated; marked as the poster's reading | `CHAIN`, `GATES`, `LEVELS` |
| T2 to T30 | the first gate 22 theorems share, with `ramanujan`, marks the theorems on T1's common body | `FIRST_GATE`, compared with T1's closures |
| T2 to T30 | how many theorems the proof cites, and how many of them have nine tenths of everything beneath | `CITED` |
| T31 | the shared chain is one part of the library that 23 theorems rest on; marked as the poster's reading | `CHAINS`, compared with T1's closures |
| T31 | the strips are nearly the same where what lies under the theorems is nearly the same | drawn from the levels; the exceptions are computed from `DEPTHS` |
| T32 | a gate whose statement is only names is where a headline statement is put together; marked as the poster's reading | the count is computed from the quoted text |
| T32 | text and export agree on which gates refer to the next directly | `CALLS`, compared with the distances of `lean-traces.json` |
| T33 | "to state" a gate: a count by the poster's own definition, said to be so on the poster | `UNDER` |
| T33 | for the gates of band 1 the statement's text names every declaration the export says it mentions | checked for each; `STATEMENTS` |
| T33 | the mentions not found under their own name are fields, constructors, instances, generated proofs; marked as the poster's reading of their names | the counts are computed |
| T35 | the declarations no file declares under their own name are fields, constructors, instances, generated proofs; marked as the poster's reading of their names | the counts are computed; `PLACED` |
| T35 | the project's part of a statement ends within ten steps, the library alone below | computed from `LEVELS` and the depth in `lean-gates.json` |
| T36 to T42 | the first part of a library name is a namespace or a type, not a file of Mathlib; said on the poster as a limit | the counts are computed; `TOPS` |
| T43 | Lean makes a `_proof_n` or auxiliary from its owner's text as it elaborates; marked as the poster's reading of the names | the counts are computed; `COUNTS` |
| T43 | a name takes in arguments the text leaves implicit, which is why an instance line may spell it only in order; a reading, said as such, and the match is marked `in order:` | `TOTALS` records how many are exact, in order and not found; `DIRECT` each line |
| T44 | the export bears out every instance line found | checked for each line; `CITED` |
| T44 | a `_proof_n` is a fact Lean needed while elaborating its owner; what a statement mentions beyond the text is fields, instances, earlier proofs; marked as readings, with the limit that mentions are not a place in the text | the counts are computed; `TOTALS` |
| T45 | every sentence on the right of band 1 (`READING`): a paraphrase of the Lean lines beside it | the lines it reads by number, the pieces of Lean it quotes (each must be in those lines), the hash of each declaration in `STATEMENTS` |
| T45 | `higher q A n` is qⁿ times the matrix of the n-th derivative on solutions; `ZeroCurvature` at a prime is the vanishing of the p-curvature: the poster's own derivation, said to be so | the three terms of the recurrence are quoted pieces of line 3 of `higher`; nothing checks the algebra |
| T45 | the usual statement of Grothendieck's p-curvature conjecture, from no source read at build time, and where the text has its shape and where it is specific; the poster says it does not claim equivalence | `STATEMENTS` (a change of text stops the build) |
| T45 | the other six first gates are each read on a poster of its own | `READ_ON` names the posters; the links must land (`check-links.py`) |
| T46 to T51 | every sentence beside a quoted line (`READING`), 683 in all: a paraphrase of the Lean lines beside it, written by hand and checked by no one who knows the mathematics | the lines it reads by number, the pieces of Lean it quotes (each must be in those lines), the hash of each declaration in `STATEMENTS` |
| T46 to T51 | the three cards under the gate's statement (`SUMMARY`): what the statement says as a whole, what it rests on, what the reading cannot say | `STATEMENTS` (a change of any text read stops the build); nothing checks the summary against the readings |
| T46 | a sentence that begins "The poster reads:" infers what a name stands for from how the text uses it | the lines it reads; marked where it stands |
| T50, T51 | the setting is the repository's own: a reading says the form of a line (a structure with these fields, an equation between these terms) and names what it does not open | the same guards; said on the poster as a limit |
| T46 to T51 | a name of the library, or of the project outside the gate's tree, is read as its name suggests and not opened | none; said in the card "What a reading leaves out" |
| T45 to T51 | the amber line under a reading, "Second reading (`T52`) …": the second reader's note, in its words | `readings-checked.json` under the reading's hash; `READINGS_SHA256` |
| T52 | every note of band 2: the second reader's words on what was wrong with a first reading, not the poster's | quoted from `readings-checked.json`; the counts are `COUNTS`, `TOTALS` |
| T52 | that the readings were written with the same language model as read them a second time, and that agreement between the two is not proof; said on the poster as its limit | none: the poster's own account of how it was made; the reader's name is the file's `by` |
| T53 | every sentence under a name in band 3: the first sentence of the library's doc comment, quoted, not the poster's | `lean-library.json` (`LIBRARY_SHA256`), read from the sources at the pinned revisions |
| T53 | a declaration under a declared prefix is a field, projection, constructor, recursor or generated proof of it; a reading of the names, said as such | the counts are computed; `COUNTS` |
| T53 | five declarations counted as the library's are the project's: the poster's inference from their names and from the library declaring nothing under that first part | `COUNTS` (the fifth number of a gate) |
| T54 | the name and the sentence of each family: the poster's grouping of tactic words, after the plugin's, not Lean's | `tools/lean-tactics/families.toml`, whose hash `lean-tactics.json` records; `FAMILIES` |
| T54 | the words in no family, read from the top, are structure fields and names that open a continued line, not tactics; below the words shown the list was not read | `TOTALS`; the words shown are computed |
| T54 | each `exact?` is the last arm of a `first | … | exact?` and runs only if the arms before it fail: read in the four lines | `LEFT_IN` |
| T54 | no step closes a goal without a proof, and the text is a hint where the export's axioms are the fact | `SORRY`, `FAMILIES` (trust is 0), and T1's `AXIOMS` through `load_uses` |
| T54 | 27 of the 29 theorems name the theorem that does the work | `WITH_BY` |
| T54 | two declarations were counted by eye and agree with the tool: a record of what was done when the poster was written, not a check the build repeats | `BY_EYE`, a literal the build does not recompute |
| T55 | a ring is the distance from the nearest theorem, so it can be less than a trace poster's distance from one theorem; the sectors' order (by mean ring), their widths and the shade (the logarithm of the count) are the diagram's own | `SECTORS` (the order), `DEPTH`, `PEAK`; the widths and shades are computed |
| T55 | "nearest of" is large for a theorem that reaches the bulk by a short route and says nothing of which theorem is harder | `NEAREST`; the caution is the poster's own |
| F1 | the page's Mathlib tag and the pinned revision are the same commit: true when `lean-library.json` was made, said with its date-less limit (a tag can be moved) | `load_library` and F1's own check of tag and commit |
| T34 | every gate a proof's text names is one reference below by the export | checked for each step; `CALLS` |
| T21 to T25 | a theorem that restates others has what lies under them under it | R1's reading of the sources, T1's `REACHES` |

## Inferred relations

The clause split, the restatement and proof-citation arrows of R1, and the declaration lines R2 links to are read
from text by the rules in `README.md`, not from Lean. Each poster says so in its subtitle or sources line.
| F4 | a log's row of band 2 is "the same" as the page's when exit code, minute and release agree | computed; `AGREEMENT`, `RUNS`, `LOGS` |
| F4 | the page's "about 110 GB" is the record's 105 units, a unit being 2³⁰ bytes | the divisor is read from `check-vm.sh` into `page-record.json`; `AGREEMENT` |
| F4 | `aws.sh` and `run.conf` were changed after the operator's hash list was made | marked on the poster as its inference; the hashes and the times it rests on are computed (`DIFFERS`) |
| F4 | `con-ron` is sampled again on 29 Dec because the probe scripts run it | the poster's own reading of the samples and the scripts' names; nothing guards it |
| F4 | none of the record's differences touches a verdict; that a log is genuine is the page's account | the poster's own; `RUNS` and `AGREEMENT` hold the verdicts' side |
