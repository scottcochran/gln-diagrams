# gln-diagrams

Generated SVG posters of the Lean proofs in [constantterm/gln](https://github.com/constantterm/gln) and of the
independent check of them reported at <https://math.mit.edu/~drew/gln/> (Andrew V. Sutherland). The posters are read
from the repository at a pinned commit, from a pinned reading of that page, and (T1) from the solution export
that page publishes. The build fails when either no
longer says what a poster draws.

**No Lean was built or elaborated.** A poster says what a statement is, as text, and what the page reports; it
does not say that anything is proved.

[![T31: the traces of the 29 theorems side by side, and the six chains of gates](https://scottcochran.github.io/gln-diagrams/diagrams/T31-traces-2026.12.30.svg)](https://scottcochran.github.io/gln-diagrams/diagrams/T31-traces-2026.12.30.svg)

## The posters

| Poster | Shows |
|---|---|
| [R1](diagrams/R1-results-2026.12.30.svg) | The 29 theorems of `Results`: 5 that restate others with an arrow from each of the 8 restated, the other 16, each with its clause count and lines; the 8 checks and their verdicts |
| [R2](diagrams/R2-clauses-2026.12.30.svg) | Every clause of the 24 theorems that restate no other: 251 clauses, 237 linked to the line of `Challenge.lean` that declares the proposition named |
| [F1](diagrams/F1-checks-2026.12.30.svg) | The verification: build machine, export, check machine, the 8 checks (6 passed, 2 no verdict at 2026-12-30 15:40 UTC), and 16 quantities the page states beside what the checkout gives |
| [F2](diagrams/F2-challenge-2026.12.30.svg) | The challenge: the 3,858 names of `comparator.json` by kind and namespace; the 37,779 lines and 5,230 declarations of `Challenge.lean` |
| [F3](diagrams/F3-library-2026.12.30.svg) | The library: 129,496 files and 18,164,368 lines in 15 directories, the matrix of 372,423 imports, and what `Results.All` reaches |
| [F4](diagrams/F4-record-2026.12.30.svg) | The page's record: the 51 files the page links (timelines, the 12 logs of the checks, build logs, memory samples, scripts, the challenge project, the challenge export), the run on one time axis, each log beside the page's row, 36 quantities the page states beside the file that gives each (35 the same, 1 not in the record), 13 beside this repository's own readings, and where the record differs from itself |
| [T1](diagrams/T1-uses-2026.12.30.svg) | Which theorem uses which, read from the 99.7 GB solution export: the declarations under each of the 29 theorems, how much of that each pair shares, the theorems reached from others, the project's theorems several proofs cite, the axioms; and the reading laid beside the graph of the same export that `leenathomas01/gln-proof-forensics` publishes: the same names and the same references, and two rules for what lies under a theorem |
| T2 to T30 | One proof traced, one poster per theorem of `Results`: what it mentions, a shortest route of references to its largest gate, the chain of gates below, the declarations by distance, the directories they are declared in, and the first gate under each of the 29 theorems. [T2](diagrams/T2-trace-ramanujan-selberg-2026.12.30.svg) `ramanujan_selberg`, [T3](diagrams/T3-trace-words-2026.12.30.svg) `words`, [T4](diagrams/T4-trace-cusp-forms-are-covers-2026.12.30.svg) `cusp_forms_are_covers`, [T5](diagrams/T5-trace-riemann-hypothesis-standard-and-pairs-2026.12.30.svg) `riemann_hypothesis_standard_and_pairs`, [T6](diagrams/T6-trace-base-change-induction-strong-artin-2026.12.30.svg) `base_change_induction_strong_artin`, [T7](diagrams/T7-trace-purity-and-riemann-hypothesis-2026.12.30.svg) `purity_and_riemann_hypothesis`, [T8](diagrams/T8-trace-eigenvalue-one-quarter-implies-artin-2026.12.30.svg) `eigenvalue_one_quarter_implies_artin`, [T9](diagrams/T9-trace-cusp-forms-equiv-irreducible-representations-2026.12.30.svg) `cusp_forms_equiv_irreducible_representations`, [T10](diagrams/T10-trace-functoriality-all-representations-2026.12.30.svg) `functoriality_all_representations`, [T11](diagrams/T11-trace-galois-to-automorphic-2026.12.30.svg) `galois_to_automorphic`, [T12](diagrams/T12-trace-riemann-hypothesis-automorphic-and-sato-tate-2026.12.30.svg) `riemann_hypothesis_automorphic_and_sato_tate`, [T13](diagrams/T13-trace-automorphic-to-galois-2026.12.30.svg) `automorphic_to_galois`, [T14](diagrams/T14-trace-arithmetic-representations-de-rham-2026.12.30.svg) `arithmetic_representations_de_rham`, [T15](diagrams/T15-trace-weight-monodromy-theorem-2026.12.30.svg) `weight_monodromy_theorem`, [T16](diagrams/T16-trace-artin-type-implies-artin-2026.12.30.svg) `artin_type_implies_artin`, [T17](diagrams/T17-trace-weights-zero-one-iff-abelian-varieties-2026.12.30.svg) `weights_zero_one_iff_abelian_varieties`, [T18](diagrams/T18-trace-hasse-weil-smooth-proper-2026.12.30.svg) `hasse_weil_smooth_proper`, [T19](diagrams/T19-trace-section-conjecture-theorem-2026.12.30.svg) `section_conjecture_theorem`, [T20](diagrams/T20-trace-p-curvature-theorem-2026.12.30.svg) `p_curvature_theorem`, [T21](diagrams/T21-trace-ramanujan-2026.12.30.svg) `ramanujan`, [T22](diagrams/T22-trace-riemannForMotives-2026.12.30.svg) `riemannForMotives`, [T23](diagrams/T23-trace-automorphyOfMotives-2026.12.30.svg) `automorphyOfMotives`, [T24](diagrams/T24-trace-grandRiemann-2026.12.30.svg) `grandRiemann`, [T25](diagrams/T25-trace-eigenvalueOneQuarter-2026.12.30.svg) `eigenvalueOneQuarter`, [T26](diagrams/T26-trace-points-are-zeros-definition-2026.12.30.svg) `points_are_zeros_definition`, [T27](diagrams/T27-trace-shtukas-definition-2026.12.30.svg) `shtukas_definition`, [T28](diagrams/T28-trace-periodRings-2026.12.30.svg) `periodRings`, [T29](diagrams/T29-trace-arthurForm-2026.12.30.svg) `arthurForm`, [T30](diagrams/T30-trace-genericTempered-2026.12.30.svg) `genericTempered` |
| [T31](diagrams/T31-traces-2026.12.30.svg) | The traces side by side: for each of the 29 theorems its size, the route to its largest gate, its declarations by distance and by directory; and the six chains of gates, each drawn once with the theorems that share it |
| [T32](diagrams/T32-gates-2026.12.30.svg) | What the gates say: the statements of the nine gates 23 theorems share, quoted from their files with the line of each proof that names the next gate, and the statements of the six other first gates |
| [T33](diagrams/T33-written-2026.12.30.svg) | What the gates are written in: the declarations each of T32's fifteen gate statements mentions, by the export; the definitions quoted for the eight gates that state little but a name, a list with first lines for the other seven; how many declarations it takes to state each |
| [T34](diagrams/T34-chains-2026.12.30.svg) | The other chains, gate by gate: the 73 gates below the first under six theorems, each statement quoted from its file, with what it takes to state it and the line of its proof that names the next gate |
| [T35](diagrams/T35-stated-2026.12.30.svg) | Below the first step: the 1,098 declarations of the project it takes to state the seven first gates, each gate's as an outline by step, with what it takes to state each declaration in turn |
| [T36](diagrams/T36-read-heads-2026.12.30.svg) | The definitions read: every declaration of the project `ArtinAllFields.EF.heads` is stated in that a file declares under its own name, quoted in full in the order of T35's outline; what the library's part is made of |
| [T37](diagrams/T37-read-ramanujan-conjecture-arthur-form-2026.12.30.svg) | The definitions read: every declaration of the project `ArthurParameters.ramanujan_conjecture_arthur_form` is stated in that a file declares under its own name, quoted in full in the order of T35's outline; what the library's part is made of |
| [T38](diagrams/T38-read-generic-tempered-of-iwahori-fixed-2026.12.30.svg) | The definitions read: every declaration of the project `ArthurParameters.generic_tempered_of_iwahori_fixed` is stated in that a file declares under its own name, quoted in full in the order of T35's outline; what the library's part is made of |
| [T39](diagrams/T39-read-grothendieck-2026.12.30.svg) | The definitions read: every declaration of the project `PCurvatureTheory.grothendieck` is stated in that a file declares under its own name, quoted in full in the order of T35's outline; what the library's part is made of |
| [T40](diagrams/T40-read-monodromy-2026.12.30.svg) | The definitions read: every declaration of the project `MainClauses.ArithmeticGeometry.Ring.monodromy` is stated in that a file declares under its own name, quoted in full in the order of T35's outline; what the library's part is made of |
| [T41](diagrams/T41-read-main-2026.12.30.svg) | The definitions read: every declaration of the project `GaussianFoundations.Points.main` is stated in that a file declares under its own name, quoted in full in the order of T35's outline; what the library's part is made of |
| [T42](diagrams/T42-read-shtukas-2026.12.30.svg) | The definitions read: every declaration of the project `AbelianMotives.shtukas` is stated in that a file declares under its own name, quoted in full in the order of T35's outline; what the library's part is made of |
| [T43](diagrams/T43-made-2026.12.30.svg) | The declarations with no line of their own: each of the 643 under the first gates put under what makes it (a field or constructor on its line, a generated proof under its declaration, an instance Lean named on the `instance` line that spells its name), counted by kind and gate |
| [T44](diagrams/T44-export-2026.12.30.svg) | What the export says of them: each of the 41 instances Lean named with its line and whether the export bears the line out (the one the text rules miss is found by it), and what the statement of each of 269 generated proofs mentions beside what its owner's text names |
| [T45](diagrams/T45-interpreted-2026.12.30.svg) | One statement interpreted: the three declarations `PCurvatureTheory.Grothendieck` is stated in, each line beside the poster's own reading in mathematical words; what the sequence of matrices is; the statement beside the conjecture it is named for |
| [T46](diagrams/T46-meant-heads-2026.12.30.svg) | A statement interpreted: the 132 declarations `ArtinAllFields.EF.heads` is stated in (347 lines), each line beside the poster's own reading; the local Langlands correspondence for GL_n, Artin's conjecture, Dedekind's, the strong Artin conjecture, induction and base change, as the text states them |
| [T47](diagrams/T47-meant-arthur-2026.12.30.svg) | A statement interpreted: the 31 declarations `ArthurParameters.ramanujan_conjecture_arthur_form` is stated in (101 lines), each line beside the poster's own reading; what the text calls a parameter and what it calls tempered |
| [T48](diagrams/T48-meant-generic-2026.12.30.svg) | A statement interpreted: the 29 declarations `ArthurParameters.generic_tempered_of_iwahori_fixed` is stated in (87 lines), each line beside the poster's own reading; 20 of them are read in T47 and only named here |
| [T49](diagrams/T49-meant-monodromy-2026.12.30.svg) | A statement interpreted: the 57 declarations `MainClauses.ArithmeticGeometry.Ring.monodromy` is stated in (154 lines), each line beside the poster's own reading; de Rham and potentially semistable as the text states them, and the hypothesis the statement takes |
| [T50](diagrams/T50-meant-points-2026.12.30.svg) | A statement interpreted: the 60 declarations `GaussianFoundations.Points.main` is stated in (309 lines), each line beside the poster's own reading; the setting is the repository's own, so the readings say the form of each line and name what lies outside it |
| [T51](diagrams/T51-meant-shtukas-2026.12.30.svg) | A statement interpreted: the 143 declarations `AbelianMotives.shtukas` is stated in (651 lines), each line beside the poster's own reading; 11 of them are read in T50 and only named here; read for form, as T50 is |
| [T52](diagrams/T52-checked-2026.12.30.svg) | The readings read a second time: what a second reader, a language model that had not seen them, says of each of the 712 readings and cards of T45 to T51 against the lines it reads (688 agreed with as written, 24 rewritten after it and agreed with then), and its note on each of the 24 |
| [T53](diagrams/T53-library-2026.12.30.svg) | The library read: the sources of Mathlib, Batteries and Lean at the revisions the checkout pins, read as text; how each declaration of the library needed to state a first gate is found in them (96.8 in 100 are placed), which directories of the library each statement is written in, and the 432 definitions the project's text refers to directly, each with the first sentence of the library's own doc comment |
| [T54](diagrams/T54-tactics-2026.12.30.svg) | The tactics: the 11,905,091 tactic steps written in the 129,497 Lean files, counted from the source text by the word that opens each; the words in 13 families (the poster's own grouping), the 16 directories by family, where each of 343 words is declared as syntax (Lean, Mathlib, Batteries, or the project, which declares 152 tactics of its own), and what the count finds: no `sorry`, `admit` or `native_decide` written as a step, 516 `sorry` tokens all in `Challenge.lean`, four `exact?` left in as last resorts, 44,713 steps in no family, the 24 longest proofs |
| [T55](diagrams/T55-wheel-2026.12.30.svg) | Depth as geometry: the 2,349,684 declarations under the 29 theorems on one wheel, rings by the least number of references from a theorem (48 rings, the fullest the 12th), sectors by directory with one for the library; each cell shaded by its count; the 145 declarations the traces name as dots, and each theorem's route and chain of gates traced through the rings; which theorem is nearest to how much |
| [T56](diagrams/T56-reach-2026.12.30.svg) | Reach: which of the 29 theorems reach three declarations the poster names (`GaussianFoundations.Seed.claim`, `Join.weilBound`, and `Main.riemann`, whose statement is the library's `RiemannHypothesis`), each quoted from its file; how far away each is, how much of what lies under a theorem uses it (26 reach the seed, at most 2.33% of what is under them uses it), the gates on every way to it, whether it is still reached with the other two taken out, and the one way from `Main.riemann` down to the seed |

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

## Releases

A release is a signed tag `vMAJOR.MINOR.PATCH`. Its posters are the assets of the GitHub release, with
`SHA256SUMS` and a `pins.json` that names every commit and derived file they were drawn from, and they are served
as SVG at <https://scottcochran.github.io/gln-diagrams/>. A release is never changed; `PLAN.md` says what the
three numbers mean. Cite a poster by its id and the tag.

## Method

The method is that of the `proof-posters` plugin published by
[riemann-diagrams](https://github.com/scottcochran/riemann-diagrams): every fact read at build time, what a poster
expects recorded as literals and compared in both directions, the bytes deterministic. `proof-posters.toml` tells
the plugin's scripts where this repository's parts are.

## Licence

Code under Apache-2.0 (`LICENSE`), prose and posters under CC BY 4.0 (`LICENSE-DOCS`), as `NOTICE` divides them.
The Lean text the posters quote is constantterm/gln's, under its Apache-2.0 licence.
