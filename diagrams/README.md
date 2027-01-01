# The diagrams: what is read, by which rule, and what is checked

## Sources

| Source | Pin | Read by |
|---|---|---|
| constantterm/gln: `Challenge.lean`, `comparator.json`, `Results/{Main,Definitions,Beyond,All}.lean`, `lean-toolchain`, `lakefile.toml` | `GLN_COMMIT`; the build fails if the checkout is elsewhere or these files are modified | `src/gln.py`, at build time |
| `src/gln-tree.json`: sizes and imports of all 129,496 files | `TREE_SHA256`, and the commit it records | `tools/scan-tree.py`, outside the build |
| `src/sutherland.json`: the facts of <https://math.mit.edu/~drew/gln/> as updated 2026-12-30 15:40 UTC | `PAGE_SHA256` | `tools/read-page.py`, outside the build |
| `src/lean-library.json`: where the library's part of each first gate's statement is, in the sources of the ten packages `lake-manifest.json` and `lean-toolchain` pin, and the doc comments of what the project refers to directly | `LIBRARY_SHA256`; the revision of every package against the checkout's `lake-manifest.json`; `MATHLIB_COMMIT`, `BATTERIES_COMMIT`, `LEAN_COMMIT` | `tools/lean-deps/library.py`, outside the build |
| `src/lean-tactics.json`: the tactic words written in every Lean file of the checkout, by family, directory and declaring line, with the `sorry` tokens and the searches left in | `TACTICS_SHA256`; the commit it records against `GLN_COMMIT`, its files against `gln-tree.json`, the revisions of the library it read against `lake-manifest.json` and `LEAN_COMMIT` | `tools/lean-tactics/tactics.py`, outside the build |
| `src/lean-depth.json`: every declaration under the theorems by its distance from the nearest and by directory | `DEPTH_SHA256`; its export and commit against `lean-traces.json`, what lies under each theorem against that theorem's trace, the names it marks against the traces' routes and chains | `tools/lean-deps/depth.py`, outside the build |
| `src/lean-crosscheck.json`: the export's references as `tools/lean-deps` reads them beside the dependency graph `leenathomas01/gln-proof-forensics` publishes with its release v0.1.0 (`gln-dependency-graph.tar`, with its size, its sha256 and the hash of each file read from it): the names, the references as pairs of nodes, what lies under each theorem by our rule and by theirs | `CROSSCHECK_SHA256`; its export, declarations and references against `lean-uses.json`; the commit of gln and the export the archive names against `GLN_COMMIT` and the page; what lies under each theorem against `lean-uses.json` | `tools/lean-deps/crosscheck.py`, outside the build |
| `src/lean-reach.json`: for three named declarations (`GaussianFoundations.Seed.claim`, `Join.weilBound`, `Main.riemann`), which theorems of `Results` reach each, how far, how many declarations under a theorem use it, the gates on every way to it, whether it is still reached with the other two taken out, its direct users, and what it takes to state it | `REACH_SHA256`; its export and commit against `lean-uses.json`, its roots against the checkout's theorems, what lies under each theorem against `lean-uses.json` | `tools/lean-deps/reach.py`, outside the build |
| `src/page-record.json`: the 51 files the page links under `record/`, `challenge/` and `exports/` (all but the solution export), each with its size and hash: the operator's log, two timelines, 12 logs of checks, three build logs counted by pattern, 504 memory samples, the challenge export decompressed and hashed | `RECORD_SHA256`; the hash of the page it was fetched from against `sutherland.json` | `tools/read-record.py`, outside the build |

`CHECKED_COMMIT` is the commit the page names. The build fails unless `git diff --name-only` between it and
`GLN_COMMIT` gives exactly `CHANGED_SINCE_CHECKED` (`README.md`).

## The rules for reading Lean as text

Nothing is elaborated. Each rule is implemented in `src/gln.py` or `tools/scan-tree.py`.

- **Theorem.** A line starting `theorem NAME : ` inside `namespace Results`, with the indented lines after it. The
  statement ends at the first `:=` outside brackets.
- **Clause.** A leaf reached by splitting a statement at ` ∧ ` outside brackets, going into a parenthesised
  conjunct, the body of a leading `∀` or `∃`, and the conclusion of ` → `. A binder after a connective takes the
  rest of the statement. Binders and hypotheses are not part of the clause's text.
- **Restatement.** A statement that is exactly a conjunction of `type_of% @NAME`.
- **Proof citation.** Another theorem of `Results` named in the proof term, not preceded by a dot or a letter.
- **Declaration of `Challenge.lean`.** A line at column 0 starting, after attributes and modifiers, with `def`,
  `abbrev`, `theorem`, `lemma`, `structure`, `class`, `inductive`, `instance`, `opaque` or `axiom`. Its name is
  prefixed by the namespaces open at that line. Declarations inside `mutual` or made by macros are not seen.
- **Declaration of a library file, and its statement.** The file is read from git at the pinned commit. The
  declaration is found by the rule above and runs through the indented lines that follow. Its statement is the
  text before the first `:=` outside brackets that is not a `let`'s (a `:=` with a `let` since the previous one);
  the rest is its proof. Variables and notation in force are not part of the text.
- **A statement mentions; to state.** From the export, not the text (`tools/lean-deps/gates.py`): a statement
  mentions the declarations its type refers to. To state a declaration counts those and, from each, what is
  needed to state it and, unless it is a theorem, what its value refers to. The definition is this repository's.
  T35's outline hangs each declaration under one declaration a step nearer the gate that refers to it (the first
  in the export): a spanning tree, not every reference.
- **A named instance.** `instance name : …` is found like any declaration when a gate or a mention is looked up;
  it is not among the names a file declares for F2 and F3.
- **What makes a declaration with no line of its own** (T43; the comment above `field_line` in `gln.py`). Its
  owner is the longest prefix of its name that its file declares. Under a `structure`, `class` or `inductive` it is
  a field or constructor if a line of the owner's text has its last name among the words before the first `:`;
  `mk` is the constructor; `toX` is the way to a parent the `extends` clause names. `_proof_n` under any other
  owner is a proof, anything else an auxiliary. A name with a part `inst…` and no declared owner above it is an
  instance Lean named: it is looked for among the `instance` lines with no name, anywhere in the checkout, in the
  namespace the name gives. A line spells the name **exactly** if the name is `inst` and the words of its type in
  order: the last part of each word, capitalised, with the notation of `gln.NOTATION` written out (`ℝ` is `Real`),
  and variables and the namespace's own last part in or out. It spells it **in order** if the first word follows
  `inst` and the other words occur in the name in that order with letters between; such lines are used only
  when no line is exact, and only the ones with the most words found. An instance is found when one line is
  left. These are readings of names and text; an in-order match is the weaker.
- **The export bears a line out** (T44). Every word of an instance line's type that is not a variable is the
  last part, capitalised, of a declaration the export says the instance's type mentions. An instance on no line
  by the text is found by the export when exactly one unnamed line of its namespace begins with its class and is
  borne out. Necessary for the line to be the instance, not sufficient.
- **A reading is tied to its lines** (T45 to T51; `interpreting.py` for T46 to T51). A reading is a sentence
  written by hand for a run of lines of one declaration, with pieces of Lean it quotes. The rule checks only
  that each piece occurs in those lines, that the readings of a declaration cover its lines once and in order,
  and that the declaration's text has the recorded hash. It does not check that the sentence is true. A
  declaration two gates share is read on one poster and named on the other (`READ_IN`), with the same record.
- **A declaration of the library is placed by its name** (T53; `tools/lean-deps/library.py`). In the sources of
  the library at the pinned revisions, by the first of: a line declares the name (the rule for the project's
  files, with an instance of no name given the name Lean would make from the words of its type); the name is
  private and names its file; a line declares a proper prefix of the name; the name is an additive spelling of
  one declared under `to_additive`. Only a package's library directories are read. The rule does not know
  macros, other attributes or `open`; a declaration under a prefix is put at the prefix's line. The doc comment
  quoted is the one that ends just above the declaring line, and T53 draws its first sentence.
- **A tactic step is a word** (T54; `tools/lean-tactics/tactics.py`, by rule 2 of the proof-posters plugin's
  `count-tactics.py`, whose docstring is the rule). Comments and strings are blanked; a declaration opens at a
  keyword in column 0; after its first `by`, a line starts a step or continues one by its indentation, and `by`,
  `;`, `<;>`, a bullet or a combinator make the next word a step. The word that opens a step is counted. The rule
  does not see a tactic run inside another or what a macro expands to, misses a step written to the right of its
  block, and counts a structure field written with arguments after a tactic block. Term-mode proofs have no steps.
  A family is `tools/lean-tactics/families.toml`'s grouping, the poster's own.
- **A tactic word is declared where a line says so** (T54). The first `syntax`, `macro` or `elab` line whose first
  atom is the word and whose category is `tactic`, or failing one `conv`: in Lean, Batteries, Mathlib, the other
  pinned packages, then the checkout. A word declared some other way has no origin; a word declared twice is given
  to the first, whatever is in scope where it is written.
- **A second reading is kept under the reading's hash** (T52; `tools/check-readings.py`). A second reader is
  given each reading under its lines and answers `agrees`, `limited` or `corrected` with a note. The answer is
  kept in `src/readings-checked.json` under a hash of the declaration's name, the lines read and the words of
  the reading, so a reading written or changed afterwards has no answer and stops the build. The rule records
  what a reader said; it does not make the reader right. The file names the reader.
- **A proof names a declaration.** A word of the proof's text equal to the last part of the declaration's name.
- **Generated proof.** A name of `comparator.json` ending `._proof_N`.
- **File, line.** A `.lean` file git tracks, `Challenge.lean` apart; a newline.
- **Import.** A line `import M`, with any of `public`, `meta`, `private`, `all`.

## What must match

| Poster | The build fails if |
|---|---|
| R1 | the theorems are not `N_THEOREMS`; a clause count differs from `COUNTS`; the restatements differ from `EXPECTED` or the proof citations from `CITES`, either way; a statement differs by one character between `Challenge.lean` and `Results/*.lean`; the challenge gives a theorem anything but `sorry`; the page's line, clause count or parts for any theorem differ from the checkout's; the page's verdicts differ from `VERDICTS`, or its summary from its own table |
| R2 | the clauses are not `N_CLAUSES`; those with a declaration found are not `N_DECLARED`; those without differ from `ABSENT` |
| F1 | a verdict differs from `VERDICTS`; any of 16 quantities compares otherwise than `AGREEMENT` says; the line gap is not `LINES_GAP` or not the page's count of removed lines; con-ron's share is not `PERCENT`; the page's summary does not count its own table; what the page says of comparator's two runs is not `RUNS`; the tag of mathlib4 that `lean-library.json` resolved is not the page's, or its commit is not the revision `lakefile.toml` pins |
| F2 | the names, their kinds, the number of first components or the largest twelve differ from `N_NAMES`, `COUNTS`, `N_ROOTS`, `TOP`; the declarations by keyword differ from `KINDS`; lines, `new_file`, `sorry` or the first line of `Results` differ from `TOTALS`; the file imports anything but Mathlib |
| F3 | a directory's files differ from `COUNTS`; files, lines, imports, reach or depth differ from `TOTALS`; a directory is not wholly reached (`UNREACHED`); the files nothing imports differ from `TOPS`; the most imported differ from `TOP`; the largest cross-directory imports differ from `HEAVIEST` |
| F4 | the record's files, bytes, logs, samples or machines differ from `TOTALS`; a check of the page has no log, or another, than `LOGS` says; a log's exit differs from `RUNS`, or from the timeline's; any of 36 quantities the page states compares with the record otherwise than `AGREEMENT` says; any of 13 compares with this repository's readings otherwise than `OURS` says; the hash list, a machine's type, a log's name or the machines the page names differ from `DIFFERS`; the timeline's count of modules compiled is not the build log's |
| T1 | the export's counts differ from `COUNTS`; what lies under a theorem differs from `CLOSURE`; the theorems reached differ from `REACHES`, or from what R1 reads in the sources; a reached theorem is not mentioned by the proof itself; the theorems several proofs cite differ from `SHARED`; the axioms differ from `AXIOMS`, under any theorem, or from those `comparator.json` permits; the common body differs from `CORE`, `SMALL`; `N_UNREACHED` |
| T1, band 5 | `lean-crosscheck.json` does not hash to `CROSSCHECK_SHA256`, was made from another export or index than `lean-uses.json`, or its archive names another commit of gln or another export; the other reading's counts differ from `SECOND`; a name is in one reading and not the other, in another order or of another kind; a pair of nodes, or a statement's, is in one and not the other; the axioms of either differ from `AXIOMS`; under a theorem, the nodes by our rule or by theirs differ from `WHOLE`; our references with a node reached whole, their graph and their report give different figures; the nodes under a theorem by their rule alone are not `N_ONLY_WHOLE`, or their list does not add up to the theorems' differences; their package no longer says what its scripts were written with |
| T56 | a declaration's file, line or text differs from `TARGETS`, or what the seed is stated in from `QUOTED`; the counts of the three differ from `USERS`; a theorem's distances differ from `REACH`, its counts of users from `USING`, the gates on its way to the seed from `WAYS`, what it reaches through the seed alone from `ONLY`; the way from `Main.riemann` to the seed differs from `FROM_RIEMANN`, or the declarations under it that use the seed are not the ones drawn; a theorem reaches the seed and not the bound; under a theorem that reaches it the seed is not reached with the other two taken out, or not all its direct users lie under the theorem; one of the three is needed to state a theorem; `Main.riemann` is stated in a declaration of the project; the axioms under one of the three are not T1's; `lean-reach.json` does not hash to `REACH_SHA256` or is of another export or commit than `lean-uses.json` |
| T1, F1 | `lean-uses.json` does not hash to `USES_SHA256`; its export's two sha256 values, lines or declaration records are not the page's; it was read at other commits than the pins |
| T2 to T30 | each trace poster against its own module: what lies under the theorem differs from `UNDER`, or from T1's file; its own references differ from `DIRECT`, `CITED`; the route or the chain of gates differs from `ROUTE`, `CHAIN`, or the route is not a shortest way to the chain's head; the largest gates differ from `GATES`; the levels differ from `LEVELS`, `MIDDLE`; the directories differ from `DIRECTORIES` or do not add up; the poster's id is not the theorem's; (T2) the placement check differs from `PLACED`, the first gates from `FIRST_GATE`; the theorems sharing the common first gate are not exactly those of T1's common body; `lean-traces.json` does not hash to `TRACE_SHA256` or is of another export or commit |
| T31 | the chains of gates, or the theorems that share each, differ from `CHAINS`; a theorem's own way into a chain differs from `ENTRIES`; a route's length or a depth differs from `ROUTES`, `DEPTHS`; a theorem's main directory is not `GaussianModel` and not in `TOP_DIRECTORY`; the theorems on the most shared chain are not those of T1's common body; a theorem's chain does not end with the chain it is drawn under; the number of traces differs from `N_THEOREMS` |
| T32 | a gate's file, line, number of statement lines or the hash of its statement differs from `STATEMENTS`, or the gates drawn are others; the line of a proof that names the next gate differs from `CALLS`; the shared chain is not `N_SHARED` gates; a gate is not declared with `theorem`; the text (the proof names the next gate) and the export (the next gate is one reference below) disagree |
| T33 | what a gate's statement mentions (the project's, the library's, those found in a file under their own name, those the statement's text names, the hash of the rows drawn) differs from `STATEMENTS`; what it takes to state it differs from `UNDER`; a declaration quoted differs from `DIRECT` in file, line, length or hash; for a gate of band 1, the text of the statement does not name every declaration the export says it mentions |
| T34 | the chains are not those of `CHAIN`; a gate's file, line, statement length or hash differs from `STATEMENTS`; the library's gates differ from `ABSENT`; what it takes to state a gate differs from `UNDER`; the line naming the next gate differs from `CALLS`; a gate the text names is not one reference below by the export |
| T35 | for a first gate, the number of declarations needed to state it or the steps they reach differ from `UNDER`, the count at each step from `LEVELS`, the outline (step, name, the declaration it hangs under, file, what it needs) from the hash in `GATES`, the number a file declares under their own name from `PLACED`, the references the text names from `CITED`; the outline does not hang together from the gate, or disagrees with the count T33 draws |
| T36 to T42 | each against its own module (`reading.py` draws them): what it takes to state the gate differs from `UNDER`; the declarations a file declares under their own name, or all of them, from `PLACED`; a declaration quoted differs from `STATEMENTS` in file, line, length or hash, or the declarations or their order are others; the library's part by first name part differs from `TOPS`, what the project refers to directly from `CITED`; a declaration is longer than the poster quotes |
| T43 | for a first gate, the declarations with no line of their own under each kind differ from `COUNTS`; the totals (all, on a line, instances Lean named, instances found) from `TOTALS`; a declaration's kind, owner, file or line from the hash in `GATES`; the `instance` line found for an instance, or whether it spells the name exactly or in order, from `DIRECT` |
| T44 | how the instances' lines are found (exactly, in order, by the export) differs from `COUNTS`; the line found by the export alone from `DIRECT`; the lines found and those the export bears out from `CITED`, or a line found has a word the export does not say the instance's type mentions; the generated proofs by what their statements mention from `TOTALS`; a proof's mentions, or which of them its owner's text names, from the hash in `GATES` |
| T45 | a declaration read differs from `STATEMENTS` in file, line, length or hash (then every reading in `READING` is re-read before the new text is recorded); a reading quotes a piece of Lean that is not in the lines it reads, or the readings do not cover each line once in order; the gate no longer states `Grothendieck` alone; the theorem's clauses or the statement's place among them differ from `CITED`; the declarations and lines quoted for the first gates differ from `COUNTS` |
| T46 to T51 | each against its own module (`interpreting.py` draws them): the gate's statement or a declaration quoted for it differs from `STATEMENTS` in file, line, length or hash, or the declarations are others (then every reading of that text in `READING` is re-read before the new text is recorded); a declaration has no reading and is not in `READ_IN`, or is read that is not quoted; a reading has no quoted piece or no text, quotes a piece of Lean that is not in the lines it reads, or the readings do not cover each line once in order; a declaration in `READ_IN` has another record on the poster named, or no reading there; the declarations quoted, their lines, those read elsewhere and the readings differ from `COUNTS`; a reading or card is not one `readings-checked.json` has a second reading of, or the file has one of a reading that is gone (T45 too) |
| T52 | the file's verdicts are not the three drawn; a reading of T45 to T51 has no second reading or the file has one of none; for a poster, the readings read and those agreed with, limited and corrected differ from `COUNTS`, their sums from `TOTALS` |
| T53 | the first gates or their order differ from `READ_ON`; for a gate, the library's declarations needed and how many each rule finds differ from `COUNTS`; the matrix of directories from the hash in `DIRECTORIES`, the largest directory of a gate from `TOP`; the definitions referred to directly with and without a doc comment, the instances and theorems from `TOTALS`; and, in `gln.load_library`, the file's counts differ from `lean-gates.json`, a package's revision from the checkout's `lake-manifest.json`, or the three linked commits from their pins |
| T54 | the rule's number is not `RULE`; the totals differ from `TOTALS`, a family's steps from `FAMILIES`, the ten most written words from `TOP`, a directory's steps from `AREAS`, the words and steps by where declared from `ORIGINS`; the files holding `sorry` are not `SORRY` or not what `gln.py` counts in the challenge file; a step of the family trust appears; the searches left in are not at `LEFT_IN`; the three longest proofs are not `HEAVIEST`; the theorems of `Results` with a `by` are not `WITH_BY`; an axiom of the export is a `sorry`; the families, the directories or the histogram do not add up to the steps |
| T55 | what lies under the theorems differs from `TOTALS`; the farthest ring from `DEPTH`, the fullest from `PEAK`; the sectors, their order or their totals from `SECTORS`; a sector's farthest ring from `FARTHEST`; the names marked are not `N_MARKS`; the theorem nearest to the most is not `NEAREST`; the project's declarations under the theorems are not `lean-uses.json`'s; a theorem's path does not start at the theorem |

All posters fail on a pin or hash mismatch, on text that overlaps or leaves the canvas, on a character outside the
embedded fonts, and on a link that is neither to an anchor the manifest lists, to the pinned commit, nor to one of
the two pages.

## What is not checked

- That any theorem is proved. F1 reports what the page reports; no check was run again, and the export was not
  downloaded.
- That a log of the page's record is the log of the run it names. F4 reads the files as text and shows that they
  agree with the page, with each other and with what this repository holds; no check was run again. The scripts
  are hashed, not traced; the build logs are counted by pattern; the files in the record's folders that the page
  does not link (the inputs, the network state, the probes' output) are not read.
- That a statement means what its name suggests.
- That the page's Mathlib tag `v4.34.1` is still the revision `lakefile.toml` pins. It was when `lean-library.json` was
  made (`git ls-remote`, recorded there); a tag can be moved and the build does not ask again.
- That a declaration of the library is where T53 places it. Placing is by name, as text; 3 in 100 are not placed.
- What a tactic did, or that a counted word is a tactic. T54 counts words in text: 44,713 steps are under words no
  family holds, mostly structure fields the rule misreads, and below the most frequent the list was not read. The
  per-word counts of the project's own tactics are upper bounds where the word is also an ordinary name.
- Whether an `exact?` left in a `first` ever runs. Only Lean elaborating the file says.
  The library's definitions are not read, only the first sentence of a doc comment quoted.
- Why the page counts 5 more lines than the checkout. F1 notes that the page says 5 lines were removed, and marks
  the connection as its own inference.
- Any proof. T1 reads which constants the export's terms mention (`tools/lean-deps`); it runs no kernel, and a
  term can mention what it does not need. Band 5 lays the reading beside a second program's reading of the same
  export (`tools/lean-deps/crosscheck.py`): the two hold the same references, which says two readers agree, not
  that either is what Lean would say; both programs were written with the same language model. Nothing here asks
  Lean, and the gates of T2 to T30 are not compared with the other reading's.
- What a gate's statement means. T32 and T34 quote statements; T33 opens the names of fifteen of them one step
  and counts what it takes to state each; T35 names every declaration of the project under seven of them and T36 to T42 quote them. T43 puts the ones with no line of their own under what makes them, by name, and T44 sets the export beside
  that; which words of an owner's text a `_proof_n` comes from is not read by anything here. T45 to T51 say what the declarations under the seven first gates mean, in the posters' own words, read a second time by a language model (T52) and checked by no one who knows the mathematics; T50 and T51 say the form of a line more often than its meaning. No other poster says what
  a definition means; the library's part is counted by name and placed in its sources by name (T53), its definitions not read; the variables and notation a statement
  uses are not shown.
- What a theorem needs. T56 says which theorems reach three declarations it chose, and through which gates; reach
  is a fact about these terms, not about the mathematics, and a declaration the poster did not name is not asked
  about. The statement of the seed is quoted and not read.
- What a proof needs. T2's gates (dominators of the reference graph, `tools/lean-deps/dom.c`) say through which
  declarations every chain of references passes, not what the argument uses.
- Where a declaration is. T2 finds a declaration's file from its name (`tools/lean-deps/trace.py`); the rule is
  tested only on private declarations, whose names carry their module, and its score is recorded (`PLACED`).
- Whose a declaration is. T1's split between the project and the library is a rule on names read as text
  (`tools/lean-deps/uses.py`), guarded only against marking a library module's private declaration as the project's.

## Checks to run

```sh
uv run python diagrams/gen-diagrams.py
P=<riemann-diagrams>/plugins/proof-posters/skills
uv run python $P/recording-expectations/scripts/check-expectations.py
uv run python $P/linking-posters/scripts/check-links.py
uv run python $P/moving-pins/scripts/determinism.py
python3 tools/read-page.py        # has the page moved?
python3 tools/scan-tree.py        # does the tree file still hold?
```

## Files

| File | What |
|---|---|
| `gen-diagrams.py` | the generator; finds `src/d_*.py` |
| `src/gln.py` | pins, readers, the text rules, shared drawing helpers |
| `src/lib.py`, `src/metrics.py`, `src/fonts/` | the drawing library and fonts, from riemann-diagrams; `tools/build-fonts.py` (also from there) rebuilt the fonts with nineteen more characters that the text quoted in T34 and T36 to T42 uses |
| `src/gating.py` | what T33 and T34 share |
| `src/reading.py` | what T36 to T42 share; their modules are written by `tools/lean-deps/record-readings.py` |
| `src/lean-library.json` | where the library's declarations under the first gates are in the library's sources, and their doc comments, by `tools/lean-deps/library.py`; pinned by `LIBRARY_SHA256` |
| `src/lean-tactics.json` | the tactic words of the sources, counted as text by `tools/lean-tactics/tactics.py` with `tools/lean-tactics/families.toml`; pinned by `TACTICS_SHA256` |
| `src/lean-depth.json` | distances from the theorems, by directory, by `tools/lean-deps/depth.py`; pinned by `DEPTH_SHA256` |
| `src/lean-crosscheck.json` | the export's references beside another program's graph of them, by `tools/lean-deps/crosscheck.py`; pinned by `CROSSCHECK_SHA256` |
| `src/lean-reach.json` | reach to three named declarations from each theorem, by `tools/lean-deps/reach.py`; pinned by `REACH_SHA256` |
| `src/page-record.json` | what the files the page links say, by `tools/read-record.py`; pinned by `RECORD_SHA256` |
| `src/readings-checked.json` | a second reader's answer on each reading of T45 to T51, by `tools/check-readings.py`; pinned by `READINGS_SHA256` |
| `src/interpreting.py` | what T46 to T51 share: the checks of a reading against its lines, and the drawing; the readings themselves are written by hand in each module |
| `src/lean-gates.json` | what each gate's statement mentions and what it takes to state it, by `tools/lean-deps/gates.py`; pinned by `GATES_SHA256` |
| `src/d_<id>_<slug>.py` | one poster each |
| `../tools/release-pins.py`, `release-notes.py`, `pages-index.py` | what `.github/workflows/release.yml` and `pages.yml` run: the release's record of its pins, its notes, the site's index |
| `manifest.json` | every poster's anchors and counts: the registry of links between posters |
