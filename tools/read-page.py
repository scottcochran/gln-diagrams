#!/usr/bin/env python3
"""Read Andrew Sutherland's verification page for constantterm/gln and write diagrams/src/sutherland.json.

The page (https://math.mit.edu/~drew/gln/) reports an independent machine check of the library and is updated as
results arrive. The posters cannot fetch it at build time, so this tool reads it once: every number, name, hash,
verdict and time the posters show is taken from the page's text by a pattern below, and written to a JSON file
that the build pins by its hash (PAGE_SHA256 in diagrams/src/gln.py). A pattern that no longer matches stops the
tool with its name: the page changed its wording, and the pattern is re-read against it, never loosened.

    python3 tools/read-page.py              # fetch, report what differs from the committed file
    python3 tools/read-page.py --update     # fetch and write diagrams/src/sutherland.json
    python3 tools/read-page.py --from FILE  # read a saved copy of the page instead of fetching
    python3 tools/read-page.py --save FILE  # also keep the page as fetched

The file holds facts, not the page's prose: two tool messages are kept verbatim (they are program output), nothing
else is quoted. Standard library only.
"""
import hashlib
import html
import json
import pathlib
import re
import sys
import urllib.request

URL = "https://math.mit.edu/~drew/gln/"
OUT = pathlib.Path(__file__).resolve().parent.parent / "diagrams" / "src" / "sutherland.json"


def text_of(page):
    """The page's text: scripts and styles dropped, a cell or block end a separator, markup removed."""
    t = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", page, flags=re.S)
    t = re.sub(r"</t[dh]>", " | ", t)
    t = re.sub(r"<(/?)(p|h\d|li|tr|div|table|pre|br|ul|ol)[^>]*>", "\n", t)
    t = html.unescape(re.sub(r"<[^>]+>", "", t))
    return re.sub(r"[ \t]+", " ", re.sub(r"\n\s*\n+", "\n", t))


def num(s):
    return int(s.replace(",", ""))


class Page:
    def __init__(self, page):
        self.raw, self.text = page, text_of(page)

    def one(self, name, pattern, flags=0):
        """The groups of the pattern's only match in the page's text."""
        found = re.findall(pattern, self.text, flags)
        if len(found) != 1:
            sys.exit(f"read-page: {name}: {len(found)} matches of {pattern!r}; the page's wording changed, "
                     "re-read it and bring the pattern up to date")
        return found[0]

    def first(self, name, pattern, flags=0):
        """The groups of the pattern's first match, for a sentence the page states more than once."""
        m = re.search(pattern, self.text, flags)
        if not m:
            sys.exit(f"read-page: {name}: no match of {pattern!r}; the page's wording changed, re-read it and "
                     "bring the pattern up to date")
        return m.groups() if m.lastindex and m.lastindex > 1 else m.group(1)

    def tables(self):
        out = []
        for t in re.findall(r"<table.*?</table>", self.raw, flags=re.S):
            rows = []
            for r in re.findall(r"<tr>(.*?)</tr>", t, flags=re.S):
                rows.append([html.unescape(re.sub(r"<[^>]+>", "", re.sub(r"<br\s*/?>", "\n", c))).strip()
                             for c in re.findall(r"<t[dh]>(.*?)</t[dh]>", r, flags=re.S)])
            out.append(rows)
        return out


def read(page):
    p = Page(page)
    d = {"url": URL, "page_sha256": hashlib.sha256(page.encode("utf-8")).hexdigest()}
    d["title"] = html.unescape(re.search(r"<title>(.*?)</title>", page, flags=re.S).group(1)).strip()
    d["author"] = p.first("author", r"Cite this page as: ([^,]+),")
    d["updated"] = p.one("updated", r"Page last updated (\d{4}-\d\d-\d\d \d\d:\d\d UTC)\.")
    href = re.findall(r'href="(https://math\.mit\.edu/~drew/[^"]*procedure[^"]*)"', page)
    if len(set(href)) != 1:
        sys.exit(f"read-page: procedure link: {sorted(set(href))}")
    d["procedure_url"] = href[0]

    # No check is still running: the sentence has no such clause, and one that comes back is a failed match.
    passed, of, note, no_verdict = p.first(
        "status", r"Status: (\d+) of (\d+) checks passed \(([^)]*)\); (\d+) gave no verdict \([^)]*\)\. "
                  r"Nothing was rejected\.")
    d["status"] = {"passed": int(passed), "of": int(of), "passed_note": note.replace(", see below", ""),
                   "running": 0, "running_names": [], "no_verdict": int(no_verdict),
                   "rejected": 0 if "Nothing was rejected." in p.text else None}
    if d["status"]["rejected"] is None:
        sys.exit("read-page: status: the page no longer says that nothing has been rejected; re-read it")

    commits = sorted(set(re.findall(r'href="https://github\.com/constantterm/gln/tree/([0-9a-f]{40})"', page)))
    if len(commits) != 1:
        sys.exit(f"read-page: commit: the page links {commits}")
    files, lines, lean, mathlib = p.one(
        "library", r"\(([\d,]+) Lean files, ([\d,]+) lines; Lean (v[\d.]+), Mathlib at its tag (v[\d.]+)\)")
    d["library"] = {"repo": "constantterm/gln", "commit": commits[0], "files": num(files), "lines": num(lines),
                    "lean": lean, "mathlib": mathlib}
    a, b, c = p.one("axioms", r"with the axioms (\S+), (\S+) and (\S+)\.")
    d["axioms"] = [a, b, c]

    names, results, aux, generated = p.one(
        "names", r"names ([\d,]+) theorems of the challenge.*?the (\d+) theorems of the namespace Results below, "
                 r"and ([\d,]+) auxiliary ones.*?\(([\d,]+) of them are proofs that Lean generates", re.S)
    ch_sha, cmp_sha = p.one("challenge hashes", r"\(([0-9a-f]{64}); comparator\.json: ([0-9a-f]{64})\)")
    lo, hi = p.one("new_file", r"new_file \(lines (\d+) to (\d+)\)")
    d["challenge"] = {"lines": num(p.one("challenge lines", r"on top of Mathlib, in ([\d,]+) lines")),
                      "names": num(names), "results": int(results), "auxiliary": num(aux), "generated": num(generated),
                      "sha256": {"Challenge.lean": ch_sha, "comparator.json": cmp_sha},
                      "new_file_lines": [int(lo), int(hi)]}

    tables = p.tables()
    by_head = {tuple(t[0][:2]): t for t in tables}
    th = by_head.get(("Theorem", "Line of Challenge.lean"))
    ck = next((t for t in tables if t[0][:2] == ["Challenge", "challenge export"]), None)
    ex = by_head.get(("File", "Download"))
    if not (th and ck and ex):
        sys.exit(f"read-page: tables: found the headers {[t[0] for t in tables]}")
    d["theorems"] = []
    for name, line, statement in (r[:3] for r in th[1:]):
        m = re.fullmatch(r"a conjunction of (\d+) clauses", statement)
        parts = None
        if not m:
            mm = re.fullmatch(r"the conjunction of the statements of (.*)", statement)
            if not mm:
                sys.exit(f"read-page: theorem table: {name}: {statement!r}")
            parts = [s.strip() for s in mm.group(1).split(",")]
        d["theorems"].append({"name": name, "line": num(line), "clauses": int(m.group(1)) if m else None,
                              "parts": parts})

    d["checks"] = []
    if len(ck) != 2:
        sys.exit(f"read-page: check table: {len(ck)} rows")
    d["checks_row"] = ck[1][0].split("\n")
    for name, cell in zip(ck[0][1:], ck[1][1:]):
        m = re.fullmatch(r"(pass|fail|rejected|running|no verdict)(?:: (.*?))?(?:\nexit (\d+), (.*? UTC)(?:, (.*))?)?", cell,
                         flags=re.S)
        if not m:
            sys.exit(f"read-page: check table: {name}: {cell!r}")
        d["checks"].append({"name": name, "verdict": m.group(1), "reason": m.group(2),
                            "exit": None if m.group(3) is None else int(m.group(3)), "time": m.group(4),
                            "note": m.group(5)})

    # which Lean release each check's tool comes from: the list above the table
    tools = {}
    for label, version in re.findall(r"^(comparator|con-leche --compare and con-ron --compare|Lean paranoid and "
                                     r"nanoda) \(Lean (v[\w.-]+)\)", p.text, flags=re.M):
        for n in label.split(" and "):
            tools[n] = version
    v = p.one("four kernels", r"Lean paranoid and nanoda \(Lean (v[\w.-]+)\), con-leche and con-ron \(Lean (v[\w.-]+)\)")
    tools.update({"Lean paranoid": v[0], "nanoda": v[0], "con-leche": v[1], "con-ron": v[1]})
    e_tag, e_lean = p.one("lean4export", r"made with lean4export \(its tag (v[\d.]+), built with Lean (v[\d.]+)\)")
    tools["challenge export"] = f"lean4export {e_tag}, Lean {e_lean}"
    missing = [c["name"] for c in d["checks"] if c["name"] not in tools]
    if missing:
        sys.exit(f"read-page: no Lean release found for the checks {missing}")
    for c in d["checks"]:
        c["tool"] = tools[c["name"]]

    bz, bt, ct, cz = p.one(
        "machines", r"The build machine ran in the zone (\S+) and was terminated at (.*? UTC); the check machine "
                    r"was created after that, at (.*? UTC), in the zone (\S+)\.")
    d["machines"] = {"build": {"zone": bz, "terminated": bt},
                     "check": {"zone": cz, "created": ct,
                               "memory": p.one("memory", r"in a network of its own \(([\d.]+ TB) of memory\)")}}
    # comparator ran twice: the first run gave no verdict, the second is the one in the table
    started, steady, removed = p.one(
        "comparator, first run", r"the run that started with the other checks \((.*? UTC)\) was still going, its "
                                 r"kernel steady at about (\d+ GB), when the check machine was removed "
                                 r"(\d+ h \d+ min) later, and it gave no verdict")
    setting = p.one("allocator setting", r"with the environment variable (MIMALLOC_\w+=\d+),")
    again, ended, took, said, okay = p.one(
        "comparator, second run", r"at (\d+ \w+ [\d:]+ UTC) we started comparator a second time on the same machine with a "
                                  r"four-line wrapper in the place of bwrap that adds this one variable to the "
                                  r"sandbox.s environment.*?comparator, its config, the two exports and Lean.s "
                                  r"kernel were the same\. It ended at (.*? UTC), after (\d+ h \d+ min), with "
                                  r"(Lean default kernel accepts the solution) and (Your solution is okay!)", re.S)
    stopped = int(p.one("comparator, stopped attempt", r"An attempt an hour earlier, .*? was stopped .*?; the "
                                                       r"timeline has it with exit code (\d+), and it is not a "
                                                       r"verdict\."))
    if "The Lean paranoid kernel in the table was run with it" not in p.text:
        sys.exit("read-page: allocator setting: the page no longer says the paranoid kernel ran with it; re-read")
    d["comparator_run"] = {"first": {"started": started, "kernel": steady, "removed_after": removed},
                           "setting": setting,
                           "second": {"started": again, "ended": ended, "took": took, "messages": [said, okay]},
                           "stopped_attempt_exit": stopped}
    cmp_row = next(c for c in d["checks"] if c["name"] == "comparator")
    if cmp_row["time"] != ended:
        sys.exit(f"read-page: comparator: the table says {cmp_row['time']}, the paragraph {ended}")

    sol, chal = ex[1], ex[2]
    decls = num(re.search(r"\(([\d,]+) declarations\)", sol[0]).group(1))
    comp, uncomp = re.search(r"([\d.]+ GB) compressed; ([\d.]+ GB) uncompressed", sol[1]).groups()
    h = re.findall(r"[0-9a-f]{64}", sol[2])
    gb, n_lines = p.one("export size", r"the export, with ([\d.]+ GB) and ([\d,]+) lines")
    if gb != uncomp or len(h) != 2:
        sys.exit(f"read-page: export: sizes {gb} and {uncomp}, hashes {h}")
    d["export"] = {"declarations": decls, "compressed": comp, "uncompressed": uncomp, "lines": num(n_lines),
                   "sha256": {"compressed": h[0], "uncompressed": h[1]},
                   "challenge": {"compressed": re.search(r"([\d.]+ MB) compressed", chal[1]).group(1),
                                 "uncompressed": re.search(r"([\d.]+ GB) uncompressed", chal[1]).group(1),
                                 "sha256": dict(re.findall(r"(compressed|uncompressed) ([0-9a-f]{64})", chal[2])),
                                 "posted": "to be posted" not in chal[1]}}
    if sorted(d["export"]["challenge"]["sha256"]) != ["compressed", "uncompressed"]:
        sys.exit(f"read-page: challenge export: hashes {chal[2]!r}")

    acc, acc_gb, acc_decl, of_decl, declined = p.one(
        "con-ron prefix", r"it accepted the first ([\d,]+) lines \(([\d.]+ GB), ([\d,]+) of the ([\d,]+) declarations\) "
                          r"and declined at ([\d,]+) lines")
    if num(of_decl) != decls:
        sys.exit(f"read-page: con-ron prefix: {of_decl} declarations, the export table says {decls}")
    d["con_ron"] = {"message": p.one("con-ron message", r"with exit code 2 and the message (declined: arena: [^:]+): "),
                    "accepted_lines": num(acc), "accepted_size": acc_gb, "accepted_declarations": num(acc_decl),
                    "declined_at_lines": num(declined),
                    "percent": int(p.one("con-ron share", r"accepted the first (\d+)% of the declarations"))}
    d["declined_v436"] = {"lean": p.one("declined release", r"con-leche and con-ron of Lean (v[\d.]+) decline"),
                          "message": p.one("declined message", r"the message (declined: in-process model of [^:]+: "
                                                               r"[a-z ]+): ")}
    words = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6}
    d["build"] = {
        "failed_first_pass": words[p.one("first pass", r"after a first build pass had failed on (\w+) modules")],
        "lines_removed": words[p.one("lines removed", r"^(\w+) lines of the sources as we first received them are "
                                                      r"not in the repository", re.M | re.I).lower()],
        "panic_modules": words[p.one("panic modules", r"Here (\w+) modules under GaussianModel")],
        "panic_messages": num(p.one("panic messages", r"\(([\d,]+) messages in the build log\)")),
    }
    return d


def main(argv):
    src = argv[argv.index("--from") + 1] if "--from" in argv else None
    if src:
        page = pathlib.Path(src).read_text(encoding="utf-8")
    else:
        req = urllib.request.Request(URL, headers={"User-Agent": "read-page"})
        with urllib.request.urlopen(req, timeout=60) as r:
            page = r.read().decode("utf-8")
    if "--save" in argv:
        pathlib.Path(argv[argv.index("--save") + 1]).write_text(page, encoding="utf-8")
    new = json.dumps(read(page), indent=1, ensure_ascii=False, sort_keys=True) + "\n"
    old = OUT.read_text(encoding="utf-8") if OUT.exists() else ""
    digest = hashlib.sha256(new.encode("utf-8")).hexdigest()
    if new == old:
        print(f"read-page: unchanged ({digest})")
        return 0
    if "--update" in argv:
        OUT.write_text(new, encoding="utf-8")
        print(f"read-page: wrote {OUT.name}; set PAGE_SHA256 in diagrams/src/gln.py to\n  {digest}\n"
              "and re-read F1 and R1's band of checks against the page")
        return 0
    a, b = (json.loads(old) if old else {}), json.loads(new)
    for k in sorted(set(a) | set(b)):
        if a.get(k) != b.get(k):
            print(f"read-page: {k} differs:\n  committed: {json.dumps(a.get(k), ensure_ascii=False)}\n"
                  f"  the page:  {json.dumps(b.get(k), ensure_ascii=False)}")
    print("read-page: the page no longer says what diagrams/src/sutherland.json records; run with --update")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
