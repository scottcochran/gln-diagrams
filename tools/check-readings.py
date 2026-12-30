#!/usr/bin/env python3
"""A second reading of the readings of T45 to T51, kept as a derived file.

The readings (`READING`, and the cards `SUMMARY`) are written by hand. This tool does not judge them. It does two
clerical things around a reader who does:

  dump DIR      writes DIR/<ID>.txt for each poster: every reading numbered, under the Lean lines it reads, so
                that a second reader can say of each whether it is a true reading of those lines.
  record DIR    reads DIR/<ID>.json, the second reader's answers ([{"n", "verdict", "note"}], one for every
                number of the dump), and writes diagrams/src/readings-checked.json. An answer is kept under the
                hash of the reading it answers, so the build can tell a reading changed after it was checked.

A verdict is `agrees`, `limited` (true as far as it goes; the note says what it leaves out) or `corrected` (the
second reader found the reading wrong or misleading, it was rewritten, and the second reader agrees with the text
now recorded; the note says what was wrong). `record` refuses any other word, a missing number, and a note
missing where one is due. Who the second reader was is given with --by and kept in the file.

After `record`: put the new hash in READINGS_SHA256 of diagrams/src/gln.py, and re-read T52.
"""
import argparse
import hashlib
import importlib
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "diagrams" / "src"))
OUT = ROOT / "diagrams" / "src" / "readings-checked.json"
VERDICTS = ("agrees", "limited", "corrected")


def items():
    """{poster: [(key, declaration or card, path, first line in file, Lean lines, reading)]} in drawn order."""
    import gln
    import interpreting
    import d_t45_reading as t45
    g = gln.load()
    A = gln.load_traces(g)
    GA = gln.load_gates(g, A)
    out = {}
    d, quoted, *_ = t45.read(g, A, GA)
    rows = []
    for name, rs in t45.READING.items():
        b = quoted[name]
        for first, last, _, text in rs:
            rows.append((interpreting.key(name, first, last, text), name, b.path, b.line + first - 1,
                         b.lines[first - 1:last], text))
    out["T45"] = rows
    for ident, mod in interpreting.MODULES.items():
        m = importlib.import_module(mod)
        d, blocks, theorems, texts = interpreting.read(g, A, GA, m.GATE)
        rows = []
        for name in [m.GATE] + [r["name"] for r, _ in blocks]:
            if name in m.READ_IN:
                continue
            path, line, lines = texts[name]
            for first, last, _, text in m.READING[name]:
                rows.append((interpreting.key(name, first, last, text), name, path, line + first - 1,
                             lines[first - 1:last], text))
        for title, _, body in m.SUMMARY:
            text = " ".join(body)
            rows.append((interpreting.key("card: " + title, 0, 0, text), "card: " + title, None, None, [], text))
        out[ident] = rows
    return g, out


def dump(where):
    g, its = items()
    where.mkdir(parents=True, exist_ok=True)
    for ident, rows in its.items():
        o = [f"{ident}: {len(rows)} readings, of the files of the checkout at {g.commit}", ""]
        last = None
        for n, (_, name, path, line, lines, text) in enumerate(rows, 1):
            if name != last:
                o += ["", "=" * 100, name + (f"    ({path})" if path else "    (the poster's summary of the whole)")]
                last = name
            o.append("")
            o += [f"    {line + i:5d}| {ln}" for i, ln in enumerate(lines)]
            o.append(f"#{n} READING: {text}")
        (where / f"{ident}.txt").write_text("\n".join(o) + "\n")
        print(f"{ident}: {len(rows)} readings")


def record(where, by):
    g, its = items()
    doc = {"commit": g.commit, "by": by, "verdicts": list(VERDICTS), "posters": {}}
    for ident, rows in its.items():
        answers = json.loads((where / f"{ident}.json").read_text())
        by_n = {a["n"]: a for a in answers}
        if sorted(by_n) != list(range(1, len(rows) + 1)) or len(answers) != len(rows):
            sys.exit(f"{ident}: answers for {len(answers)} numbers, the dump has {len(rows)}: one for each")
        got = {}
        for n, (key, name, *_rest) in enumerate(rows, 1):
            a = by_n[n]
            note = " ".join(a.get("note", "").split())
            if a["verdict"] not in VERDICTS:
                sys.exit(f"{ident} #{n}: verdict {a['verdict']!r} is none of {VERDICTS}")
            if (a["verdict"] != "agrees") != bool(note):
                sys.exit(f"{ident} #{n}: a note is due for limited and corrected, and only for them")
            if key in got:
                sys.exit(f"{ident} #{n}: two readings have the key {key}")
            got[key] = [name, a["verdict"], note]
        doc["posters"][ident] = got
    raw = (json.dumps(doc, ensure_ascii=False, indent=1, sort_keys=True) + "\n").encode()
    OUT.write_bytes(raw)
    print(f"{OUT.relative_to(ROOT)}: {sum(len(v) for v in doc['posters'].values())} readings\n"
          f"READINGS_SHA256 = \"{hashlib.sha256(raw).hexdigest()}\"")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("mode", choices=("dump", "record"))
    ap.add_argument("dir", type=pathlib.Path)
    ap.add_argument("--by", default="")
    a = ap.parse_args()
    if a.mode == "dump":
        dump(a.dir)
    elif not a.by:
        sys.exit("record needs --by: who the second reader was")
    else:
        record(a.dir, a.by)
