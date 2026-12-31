"""F1 — How the library was checked: two machines, one export, eight checks, and the page against this checkout.

Andrew Sutherland's page reports an independent check of constantterm/gln: the library built and exported on one
machine, the export checked on another that never receives the sources. This poster draws that procedure and its
results as the page states them, then puts each number the page gives beside what this checkout gives. The build
fails if a verdict, the agreement of any compared quantity, or the share of the export one checker accepted
differs from what is recorded here, or if the page is read anew (PAGE_SHA256)."""
import gln
import lib
from gln import num
from lib import Canvas

ID, SLUG = "F1", "checks"

W = 3000
G = 30
VERDICTS = {
    "challenge export": "pass", "comparator": "pass", "con-leche --compare": "pass",
    "con-ron --compare": "no verdict", "Lean paranoid": "pass", "nanoda": "pass", "con-leche": "pass",
    "con-ron": "no verdict",
}
# Each quantity the page states that the checkout can be asked for: "same", or "differs".
AGREEMENT = {
    "commit": "differs", "Lean files": "same", "lines": "differs", "Lean release": "same",
    "sha256 of Challenge.lean": "same", "sha256 of comparator.json": "same", "lines of Challenge.lean": "same",
    "theorems named": "same", "in namespace Results": "same", "generated proofs": "same", "auxiliary": "same",
    "permitted axioms": "same", "new_file command": "same", "theorem lines": "same", "clause counts": "same",
    "restatements": "same",
}
# What the page says of comparator's two runs, as this poster restates it in band 2.
RUNS = {"first": "no verdict", "second": "pass", "setting": "MIMALLOC_GENERIC_COLLECT=1000000", "stopped": 143}
LINES_GAP = 5            # the page's line count less the checkout's
PERCENT = 72             # of the export's declarations, accepted by con-ron on a prefix
# What each check establishes, in the poster's words, after the page's description of it (guarded by PAGE_SHA256).
SAYS = {
    "challenge export": "The challenge, built from `Challenge.lean` with Mathlib alone, exported without a message.",
    "comparator": "Every constant the challenge's statements use is the same in the solution; each theorem has the "
                  "challenge's statement and only the permitted axioms; Lean's kernel accepts the solution.",
    "con-leche --compare": "Each challenge theorem is matched by a solution theorem with the same statement; both "
                           "exports are checked.",
    "con-ron --compare": "The same comparison, by a second checker.",
    "Lean paranoid": "A kernel rechecks every declaration of the solution export.",
    "nanoda": "A kernel rechecks every declaration of the solution export.",
    "con-leche": "A kernel rechecks every declaration of the solution export.",
    "con-ron": "A kernel rechecks every declaration of the solution export.",
}


def compare(g):
    """(quantity, the page, this checkout, same?) for everything the page states that the checkout can answer."""
    p, ch, ts = g.page, g.challenge, g.theorems
    generated = sum(1 for n in g.names if gln.re.search(r"\._proof_\d+$", n))
    results = sum(1 for n in g.names if n.startswith(gln.NS + "."))
    pt = {t["name"][len(gln.NS) + 1:]: t for t in p["theorems"]}
    lines_ok = sum(1 for t in ts if pt[t.name]["line"] == t.ch_line)
    counted = [t for t in ts if not t.composite]
    counts_ok = sum(1 for t in counted if pt[t.name]["clauses"] == len(t.clauses))
    comp = [t for t in ts if t.composite]
    parts_ok = sum(1 for t in comp if pt[t.name]["parts"] == t.parts)
    lo, hi = p["challenge"]["new_file_lines"]
    elab = [i for i, ln in enumerate(ch.lines, 1) if ln.startswith('elab "new_file"')]
    end = elab[0]
    while ch.lines[end].startswith(" "):
        end += 1
    rows = [
        ("commit", gln.short(p["library"]["commit"]), gln.short(g.commit), p["library"]["commit"] == g.commit),
        ("Lean files", num(p["library"]["files"]), num(g.tree["files"]), p["library"]["files"] == g.tree["files"]),
        ("lines", num(p["library"]["lines"]), num(g.tree["lines"]), p["library"]["lines"] == g.tree["lines"]),
        ("Lean release", p["library"]["lean"], g.toolchain.split(":")[-1],
         p["library"]["lean"] == g.toolchain.split(":")[-1]),
        ("sha256 of Challenge.lean", p["challenge"]["sha256"][gln.CHALLENGE][:16] + "…",
         g.sha256[gln.CHALLENGE][:16] + "…", p["challenge"]["sha256"][gln.CHALLENGE] == g.sha256[gln.CHALLENGE]),
        ("sha256 of comparator.json", p["challenge"]["sha256"][gln.COMPARATOR][:16] + "…",
         g.sha256[gln.COMPARATOR][:16] + "…", p["challenge"]["sha256"][gln.COMPARATOR] == g.sha256[gln.COMPARATOR]),
        ("lines of Challenge.lean", num(p["challenge"]["lines"]), num(ch.n_lines), p["challenge"]["lines"] == ch.n_lines),
        ("theorems named", num(p["challenge"]["names"]), num(len(g.names)), p["challenge"]["names"] == len(g.names)),
        ("in namespace Results", str(p["challenge"]["results"]), str(results), p["challenge"]["results"] == results),
        ("generated proofs", num(p["challenge"]["generated"]), num(generated), p["challenge"]["generated"] == generated),
        ("auxiliary", num(p["challenge"]["auxiliary"]), num(len(g.names) - results),
         p["challenge"]["auxiliary"] == len(g.names) - results),
        ("permitted axioms", ", ".join(sorted(p["axioms"])), ", ".join(sorted(g.comparator["permitted_axioms"])),
         sorted(p["axioms"]) == sorted(g.comparator["permitted_axioms"])),
        ("new_file command", f"lines {lo} to {hi}", f"lines {elab[0]} to {end}", elab == [lo] and end == hi),
        ("theorem lines", f"{len(pt)} given", f"{lines_ok} of {len(ts)} the same", lines_ok == len(ts) == len(pt)),
        ("clause counts", f"{len(counted)} given", f"{counts_ok} of {len(counted)} the same", counts_ok == len(counted)),
        ("restatements", f"{len(comp)} given", f"{parts_ok} of {len(comp)} the same", parts_ok == len(comp)),
    ]
    return rows


def check(g, rows):
    verdicts = {c["name"]: c["verdict"] for c in g.page["checks"]}
    if verdicts != VERDICTS:
        raise ValueError(f"F1: the page's verdicts are {verdicts}, VERDICTS says {VERDICTS}; re-read the poster")
    if set(verdicts) != set(SAYS):
        raise ValueError(f"F1: SAYS describes {sorted(SAYS)}, the page has the checks {sorted(verdicts)}")
    got = {k: "same" if ok else "differs" for k, _, _, ok in rows}
    if got != AGREEMENT:
        diff = sorted(k for k in set(got) | set(AGREEMENT) if got.get(k) != AGREEMENT.get(k))
        raise ValueError(f"F1: the page and the checkout now compare otherwise on {diff}: "
                         f"{[(r[0], r[1], r[2]) for r in rows if r[0] in diff]}; AGREEMENT says "
                         f"{[(k, AGREEMENT.get(k)) for k in diff]}")
    st, run = g.page["status"], g.page["comparator_run"]
    n = {v: sum(1 for x in verdicts.values() if x == v) for v in ("pass", "running", "no verdict")}
    if (st["passed"], st["running"], st["no_verdict"], st["of"]) != (n["pass"], n["running"], n["no verdict"],
                                                                     len(verdicts)):
        raise ValueError(f"F1: the page's summary {st} does not count its own table {n}")
    got_run = {"first": "no verdict", "second": verdicts["comparator"], "setting": run["setting"],
               "stopped": run["stopped_attempt_exit"]}
    if got_run != RUNS or run["second"]["messages"] != ["Lean default kernel accepts the solution",
                                                        "Your solution is okay!"]:
        raise ValueError(f"F1: the page says of comparator's runs {run}, RUNS says {RUNS}; re-read the amber card "
                         "of band 2")
    gap = g.page["library"]["lines"] - g.tree["lines"]
    if gap != LINES_GAP or gap != g.page["build"]["lines_removed"]:
        raise ValueError(f"F1: the page counts {gap} more lines than the checkout, LINES_GAP says {LINES_GAP}, and "
                         f"the page says {g.page['build']['lines_removed']} lines were removed; re-read the note "
                         "under the comparison")
    r, e = g.page["con_ron"], g.page["export"]
    if r["percent"] != PERCENT or round(100 * r["accepted_declarations"] / e["declarations"]) != PERCENT:
        raise ValueError(f"F1: con-ron accepted {r['accepted_declarations']} of {e['declarations']} declarations, "
                         f"the page says {r['percent']}%, PERCENT says {PERCENT}")


def lb_tag(g):
    return g.page["library"]["mathlib"]


def build():
    g = gln.load()
    tagged = gln.load_library(g, gln.load_gates(g, gln.load_traces(g)))["mathlib_tag"]
    if tagged["tag"] != lb_tag(g) or tagged["commit"] != g.mathlib_rev:
        raise ValueError(f"F1: the tag {tagged['tag']} of mathlib4 was {tagged['commit']} when lean-library.json was "
                         f"made; the page names {lb_tag(g)} and lakefile.toml pins {g.mathlib_rev}: re-read the "
                         "amber card of band 3")
    rows = compare(g)
    check(g, rows)
    gln.load_uses(g)        # stops unless the export T1 read has the page's checksums, lines and declarations
    p = g.page
    lb, ex, st, mc, bd, cr = p["library"], p["export"], p["status"], p["machines"], p["build"], p["con_ron"]
    c = Canvas(ID, f"How the library was checked: two machines, one export, {st['of']} checks, and the page against "
               "this checkout",
               f"[[@{p['url']}|{p['title']}]] ({p['author']}) reports an independent check of `{gln.REPO}`, by the "
               f"procedure of [[@{p['procedure_url']}|its companion page]]: the library is built and exported on one "
               "machine with its network cut, and the export is checked on a second machine that never receives the "
               f"library's sources. As of {p['updated']}: **{st['passed']} of {st['of']} checks passed, "
               f"{st['no_verdict']} gave no verdict, {st['rejected']} rejected**; comparator passed on its second run, "
               "with a setting of Lean's memory allocator added (band 2). "
               "**Band 1** is the procedure, **band 2** each check, **band 3** every number the page states that "
               "this checkout can be asked for, side by side. Bands 1 and 2 restate the page; nothing in them was "
               "run or verified for this poster. Band 3 is computed here. The page is updated as its checks end: "
               "this poster is its state at the time above, and the build stops when `tools/read-page.py` records "
               "a later one. The files the page links (its logs and timelines) are read in `F4`.",
               W, f"[[@{p['url']}|{p['url']}]] as updated {p['updated']}, read by `tools/read-page.py` into "
               f"`diagrams/src/sutherland.json`; `{gln.REPO}` at {gln.short(g.commit)} and "
               "`diagrams/src/gln-tree.json` for band 3. The sentences on what a check establishes are the "
               "diagram's paraphrase of the page.",
               state=f"State drawn: the page as updated {p['updated']}; {gln.REPO} at {gln.short(g.commit)}")
    X0, WW = c.x0, c.x1 - c.x0

    # ---- band 1: the procedure
    y = c.y
    y += c.heading(X0, y, "1. The procedure, as the page states it")
    stages = [
        ("The library", "blue", [
            f"`{gln.REPO}` at {gln.short(lb['commit'])}",
            f"{num(lb['files'])} Lean files, {num(lb['lines'])} lines",
            f"Lean {lb['lean']}, Mathlib at its tag {lb['mathlib']}"]),
        ("The build machine", "brown", [
            f"zone {mc['build']['zone']}, its network cut from outside",
            f"built the library and exported the module `{g.comparator['solution_module']}`",
            f"a first pass failed on {bd['failed_first_pass']} modules; {bd['lines_removed']} source lines were "
            "removed, none adding or changing a declaration, and the second pass ended with no error",
            f"{num(bd['panic_messages'])} panic messages from `simp` in {bd['panic_modules']} modules, reported and "
            "passed over",
            f"terminated {mc['build']['terminated']}"]),
        ("The solution export", "teal", [
            f"{num(ex['declarations'])} declarations: the {num(p['challenge']['names'])} theorems and everything "
            "they depend on, Mathlib and Lean's library included",
            f"{ex['uncompressed']}, {num(ex['lines'])} lines; {ex['compressed']} compressed",
            f"sha256 `{ex['sha256']['uncompressed'][:16]}…`",
            "untrusted data: a kernel rechecks every declaration in it"]),
        ("The check machine", "green", [
            f"zone {mc['check']['zone']}, created {mc['check']['created']}, {mc['check']['memory']} of memory",
            "never receives the library's sources",
            "builds the challenge with Mathlib alone, from source, and exports it "
            f"({ex['challenge']['uncompressed']})",
            "then its network is cut, and each check runs in a sandbox"]),
        ("The challenge", "violet", [
            f"`Challenge.lean`, {num(p['challenge']['lines'])} lines, imports only Mathlib",
            f"`comparator.json`: {num(p['challenge']['names'])} theorems to be proved with exactly the challenge's "
            "statement",
            f"permitted axioms: {', '.join(f'`{a}`' for a in p['axioms'])}",
            f"sha256 `{p['challenge']['sha256'][gln.CHALLENGE][:16]}…`, checked on arrival"]),
    ]
    sw = (WW - 4 * 90) / 5
    hs = max(c.card(0, 0, sw, t, b, a, draw=False, size=13.5) for t, a, b in stages)
    for i, (t, a, b) in enumerate(stages):
        c.card(X0 + i * (sw + 90), y, sw, t, b, a, h=hs, size=13.5)
    for i, lab in enumerate(["built on", "exports", "copied to"]):
        x = X0 + i * (sw + 90) + sw
        c.arrow([(x + 6, y + hs / 2), (x + 84, y + hs / 2)], "grey", label=lab, lsize=11.5)
    x = X0 + 3 * (sw + 90) + sw
    c.arrow([(x + 84, y + hs / 2), (x + 6, y + hs / 2)], "grey", label="sent to", lsize=11.5)
    y += hs + 56

    # ---- band 2: the checks
    y += c.heading(X0, y, f"2. The {st['of']} checks, on the check machine")
    kw = (WW - 3 * G) / 4
    bodies = []
    for k in p["checks"]:
        b = [SAYS[k["name"]], f"tool: {k['tool']}" if k["name"] == "challenge export" else f"as bundled with Lean {k['tool']}"]
        b.append("still running" if k["exit"] is None else f"exit code {k['exit']}, {k['time']}")
        if k["note"]:
            b.append("the page's note: " + k["note"].replace(" (see below)", "").replace("’", "'"))
        if k["reason"]:
            b.append("the page's reason: " + k["reason"].replace(" (see below)", ""))
        bodies.append(b)
    hk = max(c.card(0, 0, kw, "x", b, status="built", draw=False, size=13.5) for b in bodies)
    for i, (k, b) in enumerate(zip(p["checks"], bodies)):
        r, j = divmod(i, 4)
        x, yy = X0 + j * (kw + G), y + r * (hk + G)
        acc = gln.verdict_accent(k["verdict"])
        c.card(x, yy, kw, k["name"], b, acc, h=hk, size=13.5, dash="6 4" if k["verdict"] != "pass" else None)
        c.pill(x + kw - 14, yy + 12, k["verdict"], acc, 12, solid=k["verdict"] == "pass", anchor="end")
    y += 2 * hk + G + 36
    run = p["comparator_run"]
    r1, r2 = run["first"], run["second"]
    half = (WW - G) / 2
    notes = [
        ("comparator ran twice; the pass is of the second run", "amber", [
            f"**First run**, started {r1['started']} with the other checks, Lean's settings as they come: still "
            f"going, its kernel steady at about {r1['kernel']}, when the check machine was removed "
            f"{r1['removed_after']} later. No verdict.",
            f"**Second run**, started {r2['started']} on the same machine, with a four-line wrapper in the place of "
            f"`bwrap` that adds `{run['setting']}` to the environment of the sandbox comparator starts Lean's "
            f"kernel in. By the page's account comparator, its config, the two exports and the kernel were the "
            f"same. It ended {r2['ended']}, after {r2['took']}, with `{r2['messages'][0]}` and "
            f"`{r2['messages'][1]}`. This is the pass in the table.",
            f"An attempt an hour before the second run was stopped (exit code {run['stopped_attempt_exit']}); the "
            "page does not count it as a verdict. The page says the setting makes the allocator collect freed "
            "memory less often, and that the Lean paranoid kernel in the table was run with it too.",
            "So no run of comparator without the added variable has given a verdict: the comparison's pass with "
            "Lean's settings as they come is `con-leche --compare` alone."]),
        ("The two checks with no verdict", "grey", [
            f"`con-ron` stopped with `{cr['message']}`: a size limit of the checker, not a rejection. On prefixes of "
            f"the export it accepted the first {num(cr['accepted_lines'])} lines ({cr['accepted_size']}), "
            f"{num(cr['accepted_declarations'])} of the {num(ex['declarations'])} declarations, and declined at "
            f"{num(cr['declined_at_lines'])} lines.",
            f"`con-leche` and `con-ron` of Lean {p['declined_v436']['lean']} declined the export too, with "
            f"`{p['declined_v436']['message']}`; the page's table is of the later release's."]),
    ]
    hn = max(c.card(0, 0, half, t, b, a, draw=False, size=13.5) for t, a, b in notes) + 54
    for i, (t, a, b) in enumerate(notes):
        c.card(X0 + i * (half + G), y, half, t, b, a, h=hn, size=13.5)
    bx, bw, by = X0 + half + G + 16, half - 32, y + hn - 44
    gln.bar(c, bx, by, bw, 14, [(cr["accepted_declarations"], "green"),
                                (ex["declarations"] - cr["accepted_declarations"], "grey")])
    c.text(bx, by + 32, f"{PERCENT}% of the declarations accepted by `con-ron`; the rest not checked by it", 12, "muted")
    y += hn + 44

    # ---- band 3: the page against the checkout
    n_same = sum(1 for r in rows if r[3])
    y += c.heading(X0, y, f"3. The page against this checkout: {n_same} of {len(rows)} quantities the same")
    cols = [("Quantity", 330), ("The page", 520), ("This checkout", 520), ("", 150)]
    trows = [{"cells": [k, a, b, "**same**" if ok else "**differs**"], "accent": "green" if ok else "amber"}
             for k, a, b, ok in rows]
    th = c.table(X0, y, cols, trows)
    tw = sum(w for _, w in cols)
    c.card(X0 + tw + G, y, WW - tw - G, "The two that differ, and what is not compared", [
        f"**commit**: the page checks {gln.short(g.checked)}; this checkout is at {gln.short(g.commit)}, a later "
        f"commit. Between them git reports a change to {', '.join(f'`{f}`' for f in g.changed)} and to no other "
        "file, so every Lean file is the one the page built.",
        f"**lines**: the page counts {num(lb['lines'])}, the checkout has {num(g.tree['lines'])} in the same "
        f"{num(g.tree['files'])} files, {LINES_GAP} fewer. The page also says that {bd['lines_removed']} lines of the "
        "sources as first received were deleted before the second build pass and are not in the repository. The "
        "gap and that count are the same number; that the page's count is of the sources before the deletion is this poster's "
        "inference, not something the page says.",
        "**How this checkout counts**: a file is a `.lean` file git tracks, `Challenge.lean` apart; a line is a "
        f"newline. The clause counts are by this poster's own rule, {gln.LEXICAL}.",
        f"**Compared once**: the page's Mathlib is the tag {lb['mathlib']}, the checkout's `lakefile.toml` pins "
        f"the revision {gln.short(g.mathlib_rev)}. `git ls-remote` gave {gln.short(tagged['commit'])} for the tag "
        f"`{tagged['tag']}` of mathlib4 when `lean-library.json` was made (`T53`): the same commit. A tag can be "
        "moved; the build does not ask again. No check was run again.",
        f"**The export**: downloaded and read for T1, not checked. Its two sha256 values, its {num(ex['lines'])} "
        f"lines and its {num(ex['declarations'])} declarations are as the page states, or the build fails.",
    ], accent="amber", h=th, size=13.5)
    c.ymax = max(c.ymax, y + th)
    return c
