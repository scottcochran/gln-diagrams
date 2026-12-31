# lean-tactics

Writes `diagrams/src/lean-tactics.json`, which T54 draws: the tactic words written in the Lean sources of gln,
counted as text. No Lean is built. Run outside the build, on purpose; the file is pinned by `TACTICS_SHA256`.

| File | What |
|---|---|
| `tactics.py` | the tool; its docstring states what it adds up and its rule for where a word is declared |
| `families.toml` | the families the words are sorted into: the plugin's file with this repository's additions |

## What it needs

- The gln checkout at `GLN_COMMIT`, whole and clean: every `.lean` file git tracks is read, `Challenge.lean` too.
- `count-tactics.py` of the proof-posters plugin's `reading-tactics` skill. Its `blank`, `declarations` and `steps`
  are the counting rule; the tool records its `RULE` number and its SHA-256.
- The library's sources at the revisions the checkout pins, as `tools/lean-deps/README.md` says how to fetch them
  for `library.py`: one directory per package. They are read only for where a tactic word is declared.

## Run

```sh
S=<the plugin>/skills/reading-tactics/scripts/count-tactics.py
uv run python tools/lean-tactics/tactics.py --script $S --library ../gln-lib [--checkout ../gln]
```

About three and a half minutes. It prints the new hash. Then:

1. Read the diff of `lean-tactics.json`.
2. Set `TACTICS_SHA256` in `diagrams/src/gln.py`.
3. Build T54 and fix each failing check by recording what the file now says. Read the findings one by one: each
   step of the families `trust` and `left-in`, and each file that holds `sorry`.
4. Read `unclassified` from the top. A tactic goes into `families.toml`, marked as added, and the tool is run
   again; a misreading stays.
5. Count a declaration or two by eye against the file and record them in T54's `BY_EYE`.

## The family `project`

The tool stops unless `[families.project]` holds exactly the counted words that the checkout alone declares as
tactic syntax. Its message lists the words to add or remove. Changing the family changes what the rule takes for
a known word, so run again until it passes.

## What the file does not hold

The per-declaration counts (270 MB): only totals, the directories, the words, the 24 declarations with the most
steps, the findings and the 29 theorems. Nothing about what a tactic did.
