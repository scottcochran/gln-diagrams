#!/usr/bin/env python3
"""Write the modules of the posters that read the definitions out, diagrams/src/d_t<n>_read_<gate>.py, one for
each first gate of diagrams/src/lean-gates.json, from that file and the checkout at the pinned commit.

    uv run python tools/lean-deps/record-readings.py

Each module records what the file and the sources say for its gate at the time this is run. Run it only after
lean-gates.json has been rebuilt on purpose or the pin has moved, and read the diff it makes before committing:
every changed line is a declaration a poster quotes, to re-read. It is not a way to make a failing check pass."""
import pathlib
import pprint
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "diagrams" / "src"))
import gln      # noqa: E402
import reading  # noqa: E402

FIRST = 36      # the first of these posters is T36
WHY = {
    "UNDER": "what it takes to state the gate: the project's declarations, the library's, the steps",
    "PLACED": "the project's declarations a file declares under their own name; all of them",
    "STATEMENTS": "each declaration quoted: its file, its line, its lines, sha256[:12] of its text",
    "TOPS": "the library's part by the first part of the name: the largest",
    "CITED": "the library's declarations the project's refer to directly; the three most referred to",
}

g = gln.load()
A = gln.load_traces(g)
GA = gln.load_gates(g, A)
for k, gate in enumerate(GA["first_gates"]):
    ident = f"T{FIRST + k}"
    d, order, blocks, theorems, rng = reading.read(g, A, GA, gate)
    E = reading.facts(GA, gate, order, blocks)
    out = f'"""{ident} — The definitions read: what `{gate}` is stated in, quoted.\n\n'
    out += ("What this module records is what `diagrams/src/lean-gates.json` and the files say for the gate;\n"
            "`reading.build` compares it with them in both directions, then draws. The drawing and its checks are in\n"
            '`reading.py`; `tools/lean-deps/record-readings.py` wrote this module."""\n')
    out += "import reading\n\n"
    out += f'ID = "{ident}"\nGATE = "{gate}"\nSLUG = reading.slug(GATE)\n\n'
    for name in WHY:
        out += f"# {WHY[name]}\n{name} = {pprint.pformat(E[name], width=112, sort_dicts=False, compact=True)}\n"
    names = ", ".join(f"{n}={n}" for n in WHY)
    out += f"\n\ndef build():\n    return reading.build(ID, GATE, dict({names}))\n"
    stem = gate.split(".")[-1].lower()
    (ROOT / f"diagrams/src/d_{ident.lower()}_read_{stem}.py").write_text(out, encoding="utf-8")
print(f"record-readings: {len(GA['first_gates'])} modules written")
