#!/usr/bin/env python3
"""Write the trace posters' modules, diagrams/src/d_t<n>_trace_<theorem>.py, from diagrams/src/lean-traces.json.

    uv run python tools/lean-deps/record-traces.py

Each module records what the file says of its theorem at the time this is run. Run it only after
lean-traces.json has been rebuilt on purpose (a pin moved, or trace.py's definitions changed), and read the diff
it makes before committing: the diff is the list of what changed under each theorem, and every changed line is a
sentence or a figure on a poster to re-read. It is not a way to make a failing check pass."""
import json, pathlib, pprint, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'diagrams' / 'src'))
import gln, tracing
g = gln.load()
A = json.load(open(ROOT / 'diagrams/src/lean-traces.json'))
IDS = tracing.ids(g)

def lit(v, indent=0):
    s = pprint.pformat(v, width=112, sort_dicts=False, compact=True)
    return s.replace("'", '"') if "'" in s and '"' not in s else s

def middle(lv):
    tot = sum(lv); best = None
    for lo in range(len(lv)):
        acc = 0
        for hi in range(lo, len(lv)):
            acc += lv[hi]
            if 4 * acc >= 3 * tot:
                if best is None or hi - lo < best[1] - best[0]:
                    best = (lo, hi, 100 * acc // tot)
                break
    return best

for th, tr in A['traces'].items():
    ident = IDS[th]
    lv, levels, cited = tracing.read(tr)
    d = tr['direct']
    E = [
        ("UNDER", tr['under'], "the declarations under the theorem, and the references among them"),
        ("DIRECT", {k: (len(d[k]['project']), d[k]['library']) for k in ('statement', 'proof')},
         "the theorem's own references: (the project's, the library's)"),
        ("CITED", cited, "the project's theorems the proof mentions; those with more than 90% of everything under them"),
        ("ROUTE", [r['name'] for r in tr['route']], "a shortest chain of references from the theorem to its largest gate"),
        ("CHAIN", [(c['name'], c['gates']) for c in tr['gates']['chain']], "the chain of gates, each with how many declarations it gates"),
        ("GATES", [(c['name'], c['gates']) for c in tr['gates']['largest']], "the largest gates whose nearest gate is the theorem"),
        ("LEVELS", levels, "the distances, the widest, the depth of the tree of gates, the declarations with no gate but the theorem"),
        ("MIDDLE", middle(lv), "between these two distances lie this many % (rounded down) of the declarations"),
        ("DIRECTORIES", tr['where']['directories'], "the project's declarations under the theorem, by the directory that declares them"),
    ]
    if ident == "T2":
        pc = A['placement_check']
        E += [("PLACED", (pc['private_tested'], pc['in_their_module']), "private declarations the name rules place; those placed in their own module"),
              ("FIRST_GATE", tracing.first_gates(A), "the first gate under each theorem of Results: the gate, and the theorems it is the first gate of")]
    out = f'"""{ident} — One proof traced: `{th}` followed down through what lies under it.\n\n'
    out += ("What this module records is what `diagrams/src/lean-traces.json` says of the theorem; `tracing.build` compares\n"
            "it with the file in both directions, then draws. The drawing and its checks are in `tracing.py`."
            + ("\nThis module also records the two facts every trace poster shares: the placement check and the first gates."
               if ident == "T2" else "") + '"""\n')
    out += "import tracing\n\n"
    out += f'ID = "{ident}"\nTHEOREM = "{th}"\nSLUG = tracing.slug(THEOREM)\n\n'
    for name, v, why in E:
        out += f"# {why}\n{name} = {lit(v)}\n"
    names = ", ".join(f"{n}={n}" for n, _, _ in E)
    out += f"\n\ndef build():\n    return tracing.build(ID, THEOREM, dict({names}))\n"
    (ROOT / f"diagrams/src/d_{ident.lower()}_trace_{th}.py").write_text(out)
print(f"record-traces: {len(A['traces'])} modules written")
