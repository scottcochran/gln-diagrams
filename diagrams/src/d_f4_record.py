"""F4 — The page's record: the run's timelines and logs, beside the page and beside this repository's readings.

Andrew Sutherland's page links the files of its run: the operator's log, each machine's timeline, the log of every
check, the build logs, a memory sample every five minutes, the scripts, the challenge project and the exports.
`tools/read-record.py` reads the files the page links into `src/page-record.json` (RECORD_SHA256), by the rule in
its docstring. This poster draws the run on one time axis, sets each check's log beside the page's row for it, each
number the page states beside the file of the record that gives it, and the record beside what this repository
read for itself. The build fails if a log's exit, the agreement of any compared quantity, or a difference inside
the record is not what is recorded here.

Nothing was run for this poster: a log is read as the text it is, and that it is the log of the run it names is
taken from the page."""
import datetime
import json

import gln
import lib
from gln import num
from lib import Canvas

ID, SLUG = "F4", "record"

W = 3000
G = 30
TOTALS = {"files": 51, "bytes": 261738922, "logs": 12, "memory_samples": 504, "machines": 5}
# The page's check -> the log of the record that is its run.
LOGS = {
    "challenge export": "Results-challenge-export", "comparator": "Results-comparator-collect",
    "con-leche --compare": "Results-con-leche-compare", "con-ron --compare": "Results-con-ron-compare",
    "Lean paranoid": "Results-lean-paranoid", "nanoda": "Results-nanoda", "con-leche": "Results-con-leche-v4.37",
    "con-ron": "Results-con-ron-v4.37",
}
# Every log the page links, with its exit code; None is a log with no end.
RUNS = {
    "Results-challenge-export": 0, "Results-comparator": None, "Results-comparator-collect": 0,
    "Results-comparator-collect-attempt1": 143, "Results-con-leche": 2, "Results-con-leche-compare": 0,
    "Results-con-leche-v4.37": 0, "Results-con-ron": 2, "Results-con-ron-compare": 2, "Results-con-ron-v4.37": 2,
    "Results-lean-paranoid": 0, "Results-nanoda": 0,
}
# Band 3: each quantity the page states, against the record: "same", "differs", or "not in the record".
AGREEMENT = {
    "Lean files": "same", "modules failed in the first pass": "same", "source lines removed": "same",
    "panic messages": "same", "modules with panics": "same", "build machine, zone": "same",
    "build machine, terminated": "same", "check machine, zone": "same", "check machine, created": "same",
    "solution export, sha256": "same", "solution export, sha256 compressed": "same",
    "solution export, size": "same", "challenge export, sha256 both ways": "same",
    "challenge export, sizes": "same", "declarations in the solution export": "same",
    "sha256 of Challenge.lean": "same", "sha256 of comparator.json": "same", "theorems named": "same",
    "permitted axioms": "same", "Lean release": "same", "the eight checks: exit, time, release": "same",
    "passed, no verdict": "same", "comparator, first run started": "same",
    "comparator, first run removed after": "same", "comparator, first run's kernel": "same",
    "comparator, second run started": "same", "comparator, second run ended": "same",
    "comparator, second run took": "same", "comparator, second run's messages": "same",
    "the allocator setting": "same", "the stopped attempt's exit": "same", "con-ron's message": "same",
    "the earlier release's message": "same", "con-ron on prefixes: the two sizes": "same",
    "con-ron on prefixes: what it accepted": "not in the record", "page last updated": "same",
}
# Band 4: the record against what this repository read for itself.
OURS = {
    "solution export, sha256": "same", "solution export, sha256 compressed": "same",
    "declarations in the solution export": "same", "sha256 of Challenge.lean": "same",
    "sha256 of comparator.json": "same", "`sorry` in the challenge": "same", "packages and revisions": "same",
    "Lean, the commit": "same", "Mathlib, the revision": "same", "Lean files": "same", "theorems named": "same",
    "the module exported": "same", "the toolchain file": "same",
}
# Where the record does not agree with itself, or names what the page does not.
DIFFERS = {
    "hash list": {"same": ["build-vm.sh", "operate.sh", "operator-policy.json", "operator-setup.sh"],
                  "differs": ["aws.sh", "run.conf"],
                  "not linked": ["inputs/archive.sha256", "inputs/inputs.sha256", "inputs/names-Results.txt",
                                 "inputs/parts.sha256", "inputs/theorems.txt"]},
    "machine type": {"check-gln2": ["r8a.12xlarge", "r7a.12xlarge"]},      # run.conf, then the operator's log
    "logged as": {"Results-comparator-collect-attempt1": "Results-comparator-collect"},
    "machines the page names": ["build-gln3", "check-gln"],
}
T0, T1 = "2026-12-28T00:00:00Z", "2026-12-30T18:00:00Z"
SERIES = [("comparator's kernel", "blue"), ("leanchecker-paranoid", "violet"), ("nanoda", "teal"),
          ("con-leche", "brown"), ("con-ron", "pink")]
REC = "record/"
F = {
    "op": REC + "operator/operator-log.txt", "opvm": REC + "operator/operator-vm-log.txt",
    "zones": REC + "operator/zones.txt", "hashes": REC + "operator/operator-files.sha256",
    "bt": REC + "build-gln3/final/timeline.txt", "b1": REC + "build-gln3/build.log",
    "b2": REC + "build-gln3/final/build2.log", "patch": REC + "build-gln3/final/patch/patch.diff",
    "ct": REC + "check-gln/timeline.txt", "mem": REC + "check-gln/memory.txt",
    "cb": REC + "check-gln/challenge-build.log", "pk": REC + "check-gln/packages.txt",
    "env_b": REC + "build-gln3/env.txt", "env_c": REC + "check-gln/env.txt", "conf": REC + "scripts/run.conf",
    "cvm": REC + "scripts/check-vm.sh", "probe2": REC + "scripts/probe2-vm.sh", "wrap": REC + "check-gln/wrap/bwrap",
    "sums": "exports/SHA256SUMS", "chx": "exports/Results-challenge.ndjson.zst", "names": "challenge/names-Results.txt",
    "ch": "challenge/Challenge.lean", "cj": "challenge/comparator.json", "tc": "challenge/lean-toolchain",
}


def sec(s):
    return datetime.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=datetime.timezone.utc).timestamp()


def minute(s):
    """A time of the record as the page writes one: 28 Dec 19:19 UTC."""
    return f"{int(s[8:10])} Dec {s[11:16]} UTC"


def clock(s):
    return f"{int(s[8:10])} Dec {s[11:19]}"


def took(n):
    h, rest = divmod(int(n), 3600)
    m, s = divmod(rest, 60)
    return f"{h} h {m:02d} min" if h else f"{m} min {s:02d} s"


def log_of(name):
    return f"{REC}check-gln/{name}/log"


def compare(g, r):
    """Band 3: (quantity, the page, the record, the files that give it, status)."""
    p, b, k, logs = g.page, r["build"], r["check"], r["logs"]
    files = {f["path"]: f for f in r["files"]}
    ex, sums, mc = p["export"], r["sha256sums"], r["machines"]
    run, r1, r2 = p["comparator_run"], p["comparator_run"]["first"], p["comparator_run"]["second"]
    first, second, attempt = logs["Results-comparator"], logs[LOGS["comparator"]], logs["Results-comparator-collect-attempt1"]
    rows = []

    def row(name, page, record, where, ok):
        rows.append((name, page, record, where, "same" if ok is True else ("differs" if ok is False else ok)))

    row("Lean files", num(p["library"]["files"]), num(b["lean_files"]), ["bt"], p["library"]["files"] == b["lean_files"])
    f1, f2 = b["log_first"], b["log_second"]
    row("modules failed in the first pass", str(p["build"]["failed_first_pass"]),
        f"{len(f1['failed'])} modules marked failed in the log, which has {f1['error_lines']} lines that start "
        f"`error:`; the timeline counts {b['passes'][0]['errors']} errors and exit {b['passes'][0]['exit']}",
        ["b1", "bt"], len(f1["failed"]) == p["build"]["failed_first_pass"] and f1["error_lines"] == b["passes"][0]["errors"])
    pa = b["patch"]
    row("source lines removed", str(p["build"]["lines_removed"]),
        f"{len(b['patched'])} lines in {len(set(x['file'] for x in b['patched']))} files by the timeline; the patch "
        f"removes {pa['removed']} and adds {pa['added']}, in {pa['files']} files",
        ["bt", "patch"], len(b["patched"]) == pa["removed"] == p["build"]["lines_removed"] and pa["added"] == 0)
    row("panic messages", num(p["build"]["panic_messages"]),
        f"{num(b['passes'][1]['panics'])} by the timeline; {num(f2['panic_lines'])} lines of the second pass's log hold "
        "`PANIC`", ["bt", "b2"], b["passes"][1]["panics"] == f2["panic_lines"] == p["build"]["panic_messages"])
    row("modules with panics", str(p["build"]["panic_modules"]),
        f"{len(f2['panic_files'])} files are named by the lines that name one", ["b2"],
        len(f2["panic_files"]) == p["build"]["panic_modules"])
    row("build machine, zone", p["machines"]["build"]["zone"], mc["build-gln3"]["zones"]["zone"], ["zones"],
        p["machines"]["build"]["zone"] == mc["build-gln3"]["zones"]["zone"])
    row("build machine, terminated", p["machines"]["build"]["terminated"], clock(mc["build-gln3"]["terminated"][-1]),
        ["op"], p["machines"]["build"]["terminated"] == minute(mc["build-gln3"]["terminated"][-1]))
    row("check machine, zone", p["machines"]["check"]["zone"], mc["check-gln"]["zones"]["zone"], ["zones"],
        p["machines"]["check"]["zone"] == mc["check-gln"]["zones"]["zone"])
    row("check machine, created", p["machines"]["check"]["created"], clock(mc["check-gln"]["up"][0]), ["op"],
        p["machines"]["check"]["created"] == minute(mc["check-gln"]["up"][0]))
    u = ex["sha256"]["uncompressed"]
    row("solution export, sha256", u[:16] + "…",
        f"{sums['Results-solution.ndjson'][:16]}… in the list; {b['export']['sha256'][:16]}… on the build machine",
        ["sums", "bt"], u == sums["Results-solution.ndjson"] == b["export"]["sha256"])
    row("solution export, sha256 compressed", ex["sha256"]["compressed"][:16] + "…",
        sums["Results-solution.ndjson.zst"][:16] + "… in the list", ["sums"],
        ex["sha256"]["compressed"] == sums["Results-solution.ndjson.zst"])
    row("solution export, size", ex["uncompressed"],
        f"{num(b['export']['bytes'])} bytes on the build machine, {num(k['solution_bytes'])} on the check machine",
        ["bt", "ct"], f"{b['export']['bytes'] / 1e9:.1f} GB" == ex["uncompressed"] and b["export"]["bytes"] == k["solution_bytes"])
    cx, cz = r["challenge_export"], files[F["chx"]]
    row("challenge export, sha256 both ways",
        f"{ex['challenge']['sha256']['uncompressed'][:16]}…, compressed {ex['challenge']['sha256']['compressed'][:16]}…",
        f"the list has both; the file fetched hashes to {cz['sha256'][:16]}… and, decompressed, to {cx['sha256'][:16]}…",
        ["sums", "chx"],
        ex["challenge"]["sha256"] == {"uncompressed": sums["Results-challenge.ndjson"],
                                      "compressed": sums["Results-challenge.ndjson.zst"]}
        == {"uncompressed": cx["sha256"], "compressed": cz["sha256"]})
    row("challenge export, sizes", f"{ex['challenge']['uncompressed']}, {ex['challenge']['compressed']} compressed",
        f"{num(k['challenge_export_bytes'])} bytes by the timeline and as decompressed here; the file is "
        f"{num(cz['bytes'])} bytes", ["ct", "chx"],
        f"{cx['bytes'] / 1e9:.2f} GB" == ex["challenge"]["uncompressed"] and cx["bytes"] == k["challenge_export_bytes"]
        and f"{cz['bytes'] / 1e6:.0f} MB" == ex["challenge"]["compressed"])
    acc = logs[LOGS["con-leche"]]["accepted"]
    row("declarations in the solution export", num(ex["declarations"]),
        "`con-leche` wrote that it accepted " + " and ".join(num(a) for a in acc) + " declarations",
        [log_of(LOGS["con-leche"])], acc == [ex["declarations"]])
    for name, key in ((gln.CHALLENGE, "ch"), (gln.COMPARATOR, "cj")):
        row(f"sha256 of {name}", p["challenge"]["sha256"][name][:16] + "…",
            f"the file linked hashes to {files[F[key]]['sha256'][:16]}…", [key],
            p["challenge"]["sha256"][name] == files[F[key]]["sha256"])
    nm = r["names"]
    row("theorems named", num(p["challenge"]["names"]),
        f"the name list has {num(nm['lines'])} lines: {num(nm['theorems_listed'])} of the {num(nm['theorems'])} "
        f"theorems of `comparator.json`, {nm['axioms_listed']} axioms, {len(nm['others'])} other constants",
        ["names", "cj"], p["challenge"]["names"] == nm["theorems"] == nm["theorems_listed"]
        and nm["lines"] == nm["distinct"] == nm["theorems"] + nm["axioms_listed"] + len(nm["others"]))
    row("permitted axioms", ", ".join(sorted(p["axioms"])), ", ".join(sorted(nm["axioms"])), ["cj"],
        sorted(p["axioms"]) == sorted(nm["axioms"]))
    leans = {m: [v for v, _ in r["env"][m]["lean"]] for m in r["env"]}
    row("Lean release", p["library"]["lean"],
        f"`{r['toolchain']}` in the challenge project; Lean {leans['build-gln3'][0]} on the build machine; "
        f"{', '.join(leans['check-gln'])} on the check machine", ["tc", "env_b", "env_c"],
        r["toolchain"].endswith(":" + p["library"]["lean"]) and "v" + leans["build-gln3"][0] == p["library"]["lean"]
        and "v" + leans["check-gln"][0] == p["library"]["lean"])
    eight = [(c, logs[LOGS[c["name"]]]) for c in p["checks"]]
    ok8 = [c["name"] for c, lg in eight
           if c["exit"] == lg["exit"] and c["time"] == minute(lg["end"]) and (lg["toolchain"] is None or lg["toolchain"] in c["tool"])
           and (c["verdict"] == "pass") == (lg["exit"] == 0)]
    row("the eight checks: exit, time, release", f"{len(eight)} rows", f"{len(ok8)} of {len(eight)} logs end at the "
        "page's minute with the page's exit code, run by the release the page names (band 2)",
        [], len(ok8) == len(eight))
    n0 = sum(1 for _, lg in eight if lg["exit"] == 0)
    st = p["status"]
    row("passed, no verdict", f"{st['passed']} of {st['of']}; {st['no_verdict']} gave no verdict",
        f"{n0} of the {len(eight)} logs exit 0; {len(eight) - n0} exit otherwise", ["ct"],
        (st["passed"], st["no_verdict"], st["of"]) == (n0, len(eight) - n0, len(eight)))
    row("comparator, first run started", r1["started"], clock(first["start"]), [log_of("Results-comparator")],
        r1["started"] == minute(first["start"]))
    gone = sec(k["first_ends"]["time"]) - sec(first["start"])
    row("comparator, first run removed after", r1["removed_after"],
        f"{took(gone)}: its log has no end, and the timeline closes it {clock(k['first_ends']['time'])}",
        [log_of("Results-comparator"), "ct"], took(gone) == r1["removed_after"] and first["end"] is None)
    mem = r["memory"]
    after = sorted(set(v[1] for t, v in zip(mem["times"], mem["values"]) if sec(t) > sec(second["end"])))
    unit = mem["kb_per_unit"] * 1024
    gb = [x * unit / 1e9 for x in after]
    row("comparator, first run's kernel", "about " + r1["kernel"],
        f"{' to '.join(str(x) for x in after)} units at every sample after the second run ended; a unit is "
        f"{num(mem['kb_per_unit'])} kB by the script, so {gb[0]:.0f} GB",
        ["mem", "cvm"], bool(gb) and all(f"{round(x, -1):.0f} GB" == r1["kernel"] for x in gb))
    row("comparator, second run started", r2["started"], clock(second["start"]), [log_of(LOGS["comparator"])],
        r2["started"] == minute(second["start"]))
    row("comparator, second run ended", r2["ended"], clock(second["end"]), [log_of(LOGS["comparator"])],
        r2["ended"] == minute(second["end"]))
    row("comparator, second run took", r2["took"], took(second["elapsed"]) + ", timed by `/usr/bin/time`",
        [log_of(LOGS["comparator"])], took(second["elapsed"]) == r2["took"])
    row("comparator, second run's messages", "; ".join(r2["messages"]), "; ".join(second["messages"][1:]),
        [log_of(LOGS["comparator"])], second["messages"][1:] == r2["messages"])
    row("the allocator setting", run["setting"],
        f"{k['again_wrapper']['setting']} by the timeline; the second run's command goes through the wrapper",
        ["ct", "wrap"], k["again_wrapper"]["setting"] == run["setting"] and second["wrapper"] and not first["wrapper"])
    row("the stopped attempt's exit", str(run["stopped_attempt_exit"]),
        f"{attempt['exit']}, {clock(attempt['end'])}; the timeline says {k['stopped']['exit']}",
        [log_of("Results-comparator-collect-attempt1"), "ct"],
        attempt["exit"] == k["stopped"]["exit"] == run["stopped_attempt_exit"])
    cm = "con-ron: " + p["con_ron"]["message"]
    row("con-ron's message", p["con_ron"]["message"], "both logs of the later release hold it",
        [log_of(LOGS["con-ron"]), log_of(LOGS["con-ron --compare"])],
        all(cm in logs[LOGS[n]]["messages"] for n in ("con-ron", "con-ron --compare")))
    dm = p["declined_v436"]["message"]
    row("the earlier release's message", dm, "the logs of `con-leche` and `con-ron` of v4.36.0 begin with it",
        [log_of("Results-con-leche"), log_of("Results-con-ron")],
        all(logs[f"Results-{t}"]["messages"][0].startswith(f"{t}: {dm}") and logs[f"Results-{t}"]["toolchain"] ==
            p["declined_v436"]["lean"] for t in ("con-leche", "con-ron")))
    cr = p["con_ron"]
    tried = r["probes"]["probe2-vm.sh"]
    row("con-ron on prefixes: the two sizes",
        f"accepted {num(cr['accepted_lines'])} lines, declined at {num(cr['declined_at_lines'])}",
        "both are sizes the second probe script tries", ["probe2"],
        cr["accepted_lines"] in tried and cr["declined_at_lines"] in tried)
    row("con-ron on prefixes: what it accepted",
        f"{num(cr['accepted_declarations'])} declarations, {cr['accepted_size']}",
        "the probes' output is not among the files the page links", [], "not in the record")
    row("page last updated", p["updated"], f"the operator's last line is {clock(r['operator']['last'])}", ["opvm"],
        p["updated"] == f"{r['operator']['last'][:10]} {r['operator']['last'][11:16]} UTC")
    return rows


def ours(g, r, uses, tactics):
    """Band 4: (quantity, the record, this repository, status)."""
    sums, logs, k = r["sha256sums"], r["logs"], r["check"]
    files = {f["path"]: f for f in r["files"]}
    manifest = json.loads((gln.ROOT / "lake-manifest.json").read_text(encoding="utf-8"))
    pinned = {p["name"]: p["rev"] for p in manifest["packages"]}
    packs = {p["name"]: p["rev"] for p in r["packages"]}
    posted = {p["name"]: p["rev"] for p in r["manifest"]}
    lean = dict(r["env"]["check-gln"]["lean"])
    rows = []

    def row(name, record, mine, ok):
        rows.append((name, record, mine, "same" if ok else "differs"))

    e = uses["export"]
    row("solution export, sha256", sums["Results-solution.ndjson"][:16] + "… in `SHA256SUMS`",
        f"{e['sha256']['uncompressed'][:16]}…: the copy `T1` read, hashed as it was read",
        sums["Results-solution.ndjson"] == e["sha256"]["uncompressed"])
    row("solution export, sha256 compressed", sums["Results-solution.ndjson.zst"][:16] + "… in `SHA256SUMS`",
        f"{e['sha256']['compressed'][:16]}…: the file downloaded for `T1`",
        sums["Results-solution.ndjson.zst"] == e["sha256"]["compressed"])
    acc = logs[LOGS["con-leche"]]["accepted"]
    row("declarations in the solution export", f"{num(acc[0])} accepted by `con-leche`",
        f"{num(e['counts']['records'])} declaration records counted by `tools/lean-deps`", acc == [e["counts"]["records"]])
    for name, key in ((gln.CHALLENGE, "ch"), (gln.COMPARATOR, "cj")):
        row(f"sha256 of {name}", files[F[key]]["sha256"][:16] + "…: the file the page links",
            f"{g.sha256[name][:16]}…: the checkout's", files[F[key]]["sha256"] == g.sha256[name])
    cmp_log = logs[LOGS["con-leche --compare"]]
    row("`sorry` in the challenge",
        f"{k['build_counts']['sorry']} warnings by the timeline, {k['challenge_log']['sorry_warnings']} in the build "
        f"log; `con-leche --compare` wrote of {cmp_log['axioms_justified']} axioms justified by the solution, on "
        f"{cmp_log['justified']} lines",
        f"{g.challenge.sorries} `sorry` in `Challenge.lean` by `gln.py`; {tactics['sorry_files'].get(gln.CHALLENGE)} "
        "tokens by `T54`'s count",
        k["build_counts"]["sorry"] == k["challenge_log"]["sorry_warnings"] == cmp_log["axioms_justified"]
        == cmp_log["justified"] == g.challenge.sorries == tactics["sorry_files"].get(gln.CHALLENGE))
    row("packages and revisions", f"{len(packs)} in `packages.txt`, {len(posted)} in the challenge project's manifest",
        f"{len(pinned)} in the checkout's `lake-manifest.json`", packs == posted == pinned and k["packages"] == len(packs))
    row("Lean, the commit", f"{gln.short(lean['4.34.1'])} for Lean 4.34.1 on both machines",
        f"{gln.short(gln.LEAN_COMMIT)}: `LEAN_COMMIT`, where the library posters read Lean",
        lean["4.34.1"] == gln.LEAN_COMMIT == dict(r["env"]["build-gln3"]["lean"])["4.34.1"])
    row("Mathlib, the revision", f"{gln.short(packs['mathlib'])} in `packages.txt`",
        f"{gln.short(g.mathlib_rev)} in `lakefile.toml`; `MATHLIB_COMMIT`", packs["mathlib"] == g.mathlib_rev == gln.MATHLIB_COMMIT)
    row("Lean files", f"{num(r['build']['lean_files'])} counted on the build machine",
        f"{num(g.tree['files'])} in `gln-tree.json`", r["build"]["lean_files"] == g.tree["files"])
    row("theorems named", f"{num(r['names']['theorems_listed'])} in the name list", f"{num(len(g.names))} in the "
        "checkout's `comparator.json`", r["names"]["theorems_listed"] == len(g.names))
    row("the module exported", f"`{r['build']['export']['module']}`", f"`{g.comparator['solution_module']}` in "
        "`comparator.json`", r["build"]["export"]["module"] == g.comparator["solution_module"]
        == r["comparator_json"]["solution_module"])
    row("the toolchain file", f"`{r['toolchain']}`", f"`{g.toolchain}`", r["toolchain"] == g.toolchain)
    return rows


def differences(r):
    hl = {"same": [], "differs": [], "not linked": []}
    for h in r["hash_list"]:
        hl["not linked" if h["posted"] is None else ("same" if h["same"] else "differs")].append(h["name"])
    types = {m: [v["run_conf"]["type"], v["type"][0]] for m, v in r["machines"].items()
             if [v["run_conf"]["type"]] != v["type"]}
    logged = {n: lg["logged_as"] for n, lg in r["logs"].items() if lg["logged_as"] not in (None, n)}
    return {"hash list": hl, "machine type": types, "logged as": logged,
            "machines the page names": sorted(m for m, n in r["page_names"].items() if n)}


def check(g, r, rows, mine):
    got = {"files": r["about"]["files"], "bytes": r["about"]["bytes"], "logs": len(r["logs"]),
           "memory_samples": len(r["memory"]["times"]), "machines": len(r["machines"])}
    if got != TOTALS:
        raise ValueError(f"F4: the record has {got}, TOTALS says {TOTALS}; re-read the poster")
    if set(LOGS) != {c["name"] for c in g.page["checks"]} or not set(LOGS.values()) <= set(r["logs"]):
        raise ValueError(f"F4: LOGS pairs {sorted(LOGS)} with logs; the page has the checks "
                         f"{sorted(c['name'] for c in g.page['checks'])} and the record the logs {sorted(r['logs'])}")
    exits = {n: lg["exit"] for n, lg in r["logs"].items()}
    if exits != RUNS:
        raise ValueError(f"F4: the logs exit with {exits}, RUNS says {RUNS}; re-read bands 1 and 2")
    bad = [n for n, lg in r["logs"].items() if lg["exit"] is not None and lg["exit"] not in (lg["time_exit"], 143)]
    timeline = sorted((e["name"], e["exit"]) for e in r["check"]["exits"])
    logged = sorted((lg["logged_as"], lg["exit"]) for lg in r["logs"].values() if lg["exit"] is not None)
    if bad or timeline != logged:
        raise ValueError(f"F4: a log's exit line and the timeline's differ: {bad}, {timeline}, {logged}")
    a = {k: s for k, _, _, _, s in rows}
    if a != AGREEMENT:
        diff = sorted(k for k in set(a) | set(AGREEMENT) if a.get(k) != AGREEMENT.get(k))
        raise ValueError(f"F4: the page and its record now compare otherwise on {diff}: "
                         f"{[(x[0], x[1], x[2], x[4]) for x in rows if x[0] in diff]}; AGREEMENT says "
                         f"{[(k, AGREEMENT.get(k)) for k in diff]}")
    o = {k: s for k, _, _, s in mine}
    if o != OURS:
        diff = sorted(k for k in set(o) | set(OURS) if o.get(k) != OURS.get(k))
        raise ValueError(f"F4: the record and this repository now compare otherwise on {diff}: "
                         f"{[x for x in mine if x[0] in diff]}; OURS says {[(k, OURS.get(k)) for k in diff]}")
    d = differences(r)
    if d != DIFFERS:
        raise ValueError(f"F4: inside the record, {d}; DIFFERS says {DIFFERS}; re-read band 5")
    compiled, built = r["check"]["compiled"], r["check"]["challenge_log"]["built"]
    if compiled != {k: v["modules"] for k, v in built.items() if v["modules"]}:
        raise ValueError(f"F4: the timeline says {compiled} modules were compiled, the build log marks {built}")


def build():
    g = gln.load()
    r = gln.load_record(g)
    uses, tactics = gln.load_uses(g), gln.load_tactics(g)
    rows, mine = compare(g, r), ours(g, r, uses, tactics)
    check(g, r, rows, mine)
    p, b, k, logs, mc, op = g.page, r["build"], r["check"], r["logs"], r["machines"], r["operator"]

    NAMES = {"bt": "build timeline", "ct": "check timeline", "env_b": "env.txt (build)", "env_c": "env.txt (check)"}

    def L(key, text=None):
        return gln.record_link(g, F.get(key, key), text or NAMES.get(key))

    n_same = sum(1 for x in rows if x[4] == "same")
    c = Canvas(ID, f"The page's record: {r['about']['files']} files of the run, beside the page and beside this "
               "repository's own readings",
               f"[[@{p['url']}|{p['title']}]] links the files of its run: the operator's log, each machine's "
               f"timeline, the log of every check, the build logs, a memory sample every five minutes, the scripts, "
               f"the challenge project and the exports. `F1` restates the page; this poster reads what the page "
               f"links: {r['about']['files']} files, {num(r['about']['bytes'])} bytes, every one hashed. "
               "**Band 1** is the run on one time axis, from the operator's log, the two timelines and the logs. "
               "**Band 2** is each check's log beside the page's row for it. **Band 3** is every number the page "
               f"states that a file of the record gives: {n_same} of {len(rows)} the same. **Band 4** is the record "
               "beside what this repository read for itself. **Band 5** is where the record differs from itself, "
               "what it holds that the page does not say, and what was not read. Nothing was run for this poster: "
               "a log is read as text, and that it is the log of the run it names is the page's word.",
               W, f"The files [[@{p['url']}|{p['url']}]] links under `record/`, `challenge/` and `exports/`, as "
               f"fetched when the page was at its state of {p['updated']}, read by `tools/read-record.py` (rule "
               f"{r['about']['rule']}) into `diagrams/src/page-record.json`; the solution export is not fetched "
               "again, its hashes are those `lean-uses.json` records. A link to a file of the record is to the "
               "page's server, where the file can change; the derived file holds the hash of what was read.",
               state=f"State drawn: the page as updated {p['updated']} and the files it linked then; {gln.REPO} at "
               f"{gln.short(g.commit)}")
    X0, WW = c.x0, c.x1 - c.x0

    # ---- band 1: the run on one axis
    y = c.y
    y += c.heading(X0, y, "1. The run on one time axis (UTC), as the record's files give it")
    LW = 470
    ax0, ax1 = X0 + LW, c.x1 - 20
    t0, t1 = sec(T0), sec(T1)

    def tx(s):
        return ax0 + (ax1 - ax0) * (sec(s) - t0) / (t1 - t0)

    def ex_acc(code):
        return "green" if code == 0 else ("amber" if code == 143 else "grey")

    lanes = []     # (label, start, end, accent, dash, note) or a group title
    lanes.append(f"The machines, from {L('op')} and {L('opvm')}: started, network cut, terminated")
    lanes.append((f"operator · {op['type']} · {op['zones']['zone']}", op["up"], op["terminated"], "brown", None,
                  f"up {clock(op['up'])}, terminated {clock(op['terminated'])}"))
    for m in sorted(mc):
        v = mc[m]
        zone = f" · {v['zones']['zone']}" if v["zones"] else ""
        refused = f"; {v['refused']} starts refused for want of capacity" if v["refused"] else ""
        lanes.append((f"`{m}` · {v['type'][0]}, {v['market'][0]}{zone}", v["up"][0], v["terminated"][-1],
                      "blue" if m.startswith("build") else "teal", None,
                      f"up {clock(v['up'][0])}, cut {v['cut'][0][11:19]}, terminated {clock(v['terminated'][-1])}{refused}"))
    p1, p2 = b["passes"]
    lanes.append(f"On `{b['machine']}`, from {L('bt', 'its timeline')}: {b['cpus']} cpus, {b['memory_gb']} units of "
                 f"memory; {num(b['lean_files'])} Lean files")
    lanes.append(("first build pass", b["build_start"], p1["exit_time"], "amber", None,
                  f"exit {p1['exit']}: {p1['errors']} errors, {p1['sorry']} `sorry` warnings"))
    lanes.append(("second build pass", b["resumed"], p2["exit_time"], "green", None,
                  f"{len(b['patched'])} lines deleted first; exit {p2['exit']}: {p2['errors']} errors, "
                  f"{num(p2['panics'])} panics, {p2['sorry']} `sorry` warnings"))
    lanes.append(("export", p2["exit_time"], b["export"]["time"], "teal", None,
                  f"`{b['export']['module']}`, exit {b['export']['exit']}, {num(b['export']['bytes'])} bytes"))
    lanes.append(f"On `{k['machine']}`, from {L('ct', 'its timeline')} and the logs: {k['cpus']} cpus, "
                 f"{num(k['memory_gb'])} units of memory; network cut {k['cut'][11:19]}")
    lanes.append(("challenge build", k["build_start"], k["build_exit"]["time"], "violet", None,
                  f"exit {k['build_exit']['exit']}: {k['build_counts']['sorry']} `sorry` warnings, "
                  f"{k['build_counts']['errors']} errors, {k['build_counts']['panics']} panics"))
    for n in sorted(logs, key=lambda n: (logs[n]["start"], n)):
        lg = logs[n]
        end = lg["end"] or k["first_ends"]["time"]
        note = (f"exit {lg['exit']} after {took(lg['elapsed'])}" if lg["end"]
                else f"no end in its log; closed by the timeline {clock(end)}")
        lanes.append((gln.record_link(g, log_of(n), n), lg["start"], end, ex_acc(lg["exit"]),
                      None if lg["exit"] == 0 else "5 3", note))
    RH = 27
    top = y + 26
    hrs = int((t1 - t0) // 3600)
    body_h = sum(RH + (10 if isinstance(x, str) else 0) for x in lanes)
    MH = 250
    for h in range(0, hrs + 1, 6):
        x = ax0 + (ax1 - ax0) * h / hrs
        c.line(x, top - 4, x, top + body_h + MH + 46, "line", 1.0, None if h % 24 == 0 else "2 4")
        d = 28 + h // 24
        c.text(x, top - 10, f"{d} Dec {h % 24:02d}:00" if h % 24 == 0 else f"{h % 24:02d}:00", 11.5,
               "muted" if h % 24 == 0 else "faint", anchor="middle", bold=h % 24 == 0)
    yy = top
    for ln in lanes:
        if isinstance(ln, str):
            yy += 10
            c.text(X0, yy + 18, ln, 13, "ink", bold=True)
            yy += RH
            continue
        label, s, e, acc, dash, note = ln
        c.text(X0 + 14, yy + 18, label, 12.5, "ink")
        xa, xb = tx(s), max(tx(e), tx(s) + 3)
        d = f' stroke-dasharray="{dash}"' if dash else ""
        c.add(f'<rect x="{xa:.1f}" y="{yy + 5:.1f}" width="{xb - xa:.1f}" height="{RH - 10}" rx="3" '
              f'{lib.fs(acc + "-t", acc)} stroke-width="1.5"{d}/>', yy + RH)
        nw = lib.text_width(note.replace("`", ""), 12)
        if xb + 10 + nw < ax1:
            c.text(xb + 10, yy + 18, note, 12, "muted")
        elif xb - xa > nw + 20:
            c.text(xa + 10, yy + 18, note, 12, "muted")
        else:
            c.text(xa - 10, yy + 18, note, 12, "muted", anchor="end")
        yy += RH
    # memory
    mem = r["memory"]
    my0 = yy + 34
    c.text(X0, my0 + 4, "Memory of each checker's process", 13, "ink", bold=True)
    c.para(X0, my0 + 12, LW - 40, f"{len(mem['times'])} samples of {L('mem')}, one every five minutes. The file "
           f"writes GB; {L('cvm')} divides kilobytes by {num(mem['kb_per_unit'])}, so a unit is 2³⁰ bytes. From "
           "29 Dec 18:31 two kernels of comparator run and the file gives their sum. `con-ron` is sampled again "
           "on 29 Dec, after its logs ended: the probe scripts run it on prefixes of the export.", 12, "muted")
    top_v = 240
    for v in range(0, top_v + 1, 40):
        yv = my0 + MH - MH * v / top_v
        c.line(ax0, yv, ax1, yv, "line", 1.0, "2 4" if v else None)
        c.text(ax0 - 8, yv + 4, str(v), 11.5, "faint", anchor="end")
    for i, (name, acc) in enumerate(SERIES):
        col, run = mem["columns"].index(name), []
        for t, vals in zip(mem["times"] + [None], mem["values"] + [None]):
            v = vals[col] if vals else None
            if v is None:
                if len(run) > 1:
                    c.add(f'<polyline points="{" ".join(run)}" {lib.sonly(acc)} stroke-width="2"/>', my0 + MH)
                elif run:
                    x, yv = run[0].split(",")
                    c.add(f'<circle cx="{x}" cy="{yv}" r="2.2" {lib.fs(acc, acc)}/>', my0 + MH)
                run = []
            else:
                run.append(f"{tx(t):.1f},{my0 + MH - MH * v / top_v:.1f}")
    c.legend(ax0, my0 + MH + 14, [("line", acc, name) for name, acc in SERIES], title="Lines", size=12.5)
    peak = {name: max(v[mem["columns"].index(name)] or 0 for v in mem["values"]) for name, _ in SERIES}
    low = min(v[0] for v in mem["values"])
    c.text(ax1, my0 + MH + 27, "highest sample: " + ", ".join(f"{n} {peak[n]}" for n, _ in SERIES) +
           f"; least memory available {num(low)}", 12, "muted", anchor="end")
    y = my0 + MH + 70

    # ---- band 2: each log beside the page's row
    y += c.heading(X0, y, f"2. The {len(logs)} logs of the checks, each beside what the page says of it")
    by_log = {v: next(x for x in p["checks"] if x["name"] == kk) for kk, v in LOGS.items()}
    run = p["comparator_run"]
    other = {
        "Results-comparator": f"comparator's first run: started {run['first']['started']}, no verdict; not a row of "
                              "the page's table",
        "Results-comparator-collect-attempt1": f"the stopped attempt, exit code {run['stopped_attempt_exit']}; not "
                                               "counted by the page",
        "Results-con-leche": f"of Lean {p['declined_v436']['lean']}: declined the export; not a row of the table",
        "Results-con-ron": f"of Lean {p['declined_v436']['lean']}: declined the export; not a row of the table",
    }
    if set(other) | set(by_log) != set(logs):
        raise ValueError("F4: band 2 does not place every log")
    trows = []
    for n in sorted(logs, key=lambda n: (n not in by_log, logs[n]["start"], n)):
        lg = logs[n]
        how = [lg["tool"]] + ([lg["toolchain"]] if lg["toolchain"] else []) + (["`--compare`"] if lg["compare"] else []) \
            + ([f"{lg['jobs']} jobs"] if lg["jobs"] else []) + [f"`{e}`" for e in lg["env"]] \
            + (["through the wrapper"] if lg["wrapper"] else []) + (["in the sandbox script"] if lg["sandbox"] else [])
        wrote = [f"`{m}`" for m in lg["messages"] if not m.startswith("Command ")]
        if lg["accepted"]:
            wrote = [w for w in wrote if "accepted" not in w]
            wrote.append(f"accepted {num(lg['accepted'][0])} declarations" + (
                f", {lg['axioms_justified']} axioms justified by the solution on {lg['justified']} lines"
                if lg["axioms_justified"] else ""))
        if lg["peak_rss_gib"]:
            wrote.append(f"peak RSS {lg['peak_rss_gib'][-1]} GiB by its own count")
        if n in by_log:
            ck = by_log[n]
            ok = ck["exit"] == lg["exit"] and ck["time"] == minute(lg["end"]) and (
                lg["toolchain"] is None or lg["toolchain"] in ck["tool"])
            page = f"**{ck['name']}** · {ck['tool']} · {ck['verdict']} · exit {ck['exit']}, {ck['time']}"
            last, acc = ("**same**" if ok else "**differs**"), gln.verdict_accent(ck["verdict"])
        else:
            page, last, acc = other[n], "not in the table", "amber" if lg["exit"] == 143 else "grey"
        trows.append({"cells": [gln.record_link(g, log_of(n), n), ", ".join(how), clock(lg["start"]),
                                clock(lg["end"]) if lg["end"] else "no end", took(lg["elapsed"]) if lg["end"] else "",
                                "" if lg["exit"] is None else str(lg["exit"]), "; ".join(wrote) or "nothing",
                                page, last], "accent": acc})
    cols = [("The log", 330), ("Run as", 400), ("Started", 140), ("Ended", 140), ("Took", 120), ("Exit", 60),
            ("What the tool wrote", 800), ("The page", 0), ("", 150)]
    rest = WW - sum(w for _, w in cols)
    cols = [(t, w or rest) for t, w in cols]
    y += c.table(X0, y, cols, trows) + 44

    # ---- band 3: the page against its record
    y += c.heading(X0, y, f"3. The page against its record: {n_same} of {len(rows)} quantities the same")
    acc_of = {"same": "green", "differs": "amber", "not in the record": "grey"}
    cols = [("Quantity", 360), ("The page", 560), ("The record", 0), ("Read from", 420), ("", 170)]
    rest = WW - sum(w for _, w in cols)
    cols = [(t, w or rest) for t, w in cols]
    trows = [{"cells": [q, a, bb, ", ".join(dict.fromkeys(L(x) if x in F else gln.record_link(g, x, x.split("/")[-2]) for x in where))
                        or "band 2" if q.startswith("the eight") else ", ".join(dict.fromkeys(
                            L(x) if x in F else gln.record_link(g, x, x.split("/")[-2]) for x in where)),
                        f"**{s}**"], "accent": acc_of[s]} for q, a, bb, where, s in rows]
    y += c.table(X0, y, cols, trows) + 44

    # ---- band 4: the record against this repository
    m_same = sum(1 for x in mine if x[3] == "same")
    y += c.heading(X0, y, f"4. The record against what this repository read for itself: {m_same} of {len(mine)} the same")
    cols = [("Quantity", 360), ("The record", 1000), ("This repository", 0), ("", 170)]
    rest = WW - sum(w for _, w in cols)
    cols = [(t, w or rest) for t, w in cols]
    trows = [{"cells": [q, a, bb, f"**{s}**"], "accent": acc_of[s]} for q, a, bb, s in mine]
    y += c.table(X0, y, cols, trows) + 44

    # ---- band 5: inside the record
    y += c.heading(X0, y, "5. Inside the record: what the page does not say, where the record differs from itself, "
                   "what was not read")
    d = DIFFERS
    g2 = mc["check-gln2"]
    cw = (WW - 2 * G) / 3
    cmp_log, leche = logs[LOGS["con-leche --compare"]], logs[LOGS["con-leche"]]
    cards = [
        ("What the record holds that the page's table does not", "blue", [
            f"**Five machines and an operator.** The page names `{'` and `'.join(d['machines the page names'])}`. "
            f"{L('op')} also has `build-gln` and `build-gln2`, started {clock(mc['build-gln']['up'][0])} and "
            f"{clock(mc['build-gln2']['up'][0])} and both terminated by {clock(mc['build-gln2']['terminated'][0])}, "
            f"and `check-gln2`, started {clock(g2['up'][0])} and terminated {clock(g2['terminated'][0])}. No "
            "timeline or log of these three is among the files the page links.",
            f"**Where the first comparator went.** The check machine's timeline closes the first run without a "
            f"verdict and says the same check runs on `{k['first_ends']['continues_on']}`. That machine was "
            f"terminated {took(sec(g2['terminated'][0]) - sec(k['first_ends']['time']))} later; the record the page "
            "links holds no result from it.",
            f"**Twelve logs, not eight.** Besides the eight of the table: the first comparator, the stopped "
            f"attempt, and `con-leche` and `con-ron` of v4.36.0, which declined in "
            f"{took(logs['Results-con-leche']['elapsed'])} and {took(logs['Results-con-ron']['elapsed'])}.",
            f"**What `con-leche --compare` wrote.** It accepted {num(cmp_log['accepted'][0])} declarations of the "
            f"challenge export, with {cmp_log['axioms_justified']} axioms justified by the solution: one line for "
            f"each, all of kind `{'`, `'.join(cmp_log['justified_kinds'])}`. That count is the challenge's "
            "`sorry` count (band 4).",
            f"**The challenge build.** {num(k['challenge_log']['completed_jobs'])} jobs; compiled from source: "
            + ", ".join(f"{kk} {num(v)}" for kk, v in sorted(k["compiled"].items(), key=lambda x: -x[1]))
            + " modules, by the timeline and by the build log's own marks.",
            f"**The build.** The second pass's log ends with {num(b['log_second']['completed_jobs'])} jobs "
            f"completed. Before the export, {b['deleted_gb']} GB of intermediate files were deleted to make room.",
        ]),
        ("Where the record differs from itself", "amber", [
            f"**The operator's hash list.** {L('hashes')} lists {len(r['hash_list'])} files. "
            f"{len(d['hash list']['same'])} of the scripts the page links hash to the list's value: "
            + ", ".join(f"`{x}`" for x in d["hash list"]["same"]) + f". {len(d['hash list']['differs'])} do not: "
            + " and ".join(f"`{x}`" for x in d["hash list"]["differs"]) + f". The other "
            f"{len(d['hash list']['not linked'])} are inputs the page does not link.",
            f"The list's files were copied to the operator {clock(op['copied_to_at'])}; the linked {L('conf')} names `check-gln2`, a machine first started "
            f"{clock(g2['up'][0])}. That the two scripts were changed after the list was made is this poster's "
            "inference: the record does not say it.",
            f"**One machine's type.** {L('conf')} gives `check-gln2` as {d['machine type']['check-gln2'][0]}; "
            f"{L('op')} and {L('zones')} say {d['machine type']['check-gln2'][1]} was started, after "
            f"{g2['refused']} starts were refused for want of capacity.",
            "**One log's name.** The folder `Results-comparator-collect-attempt1` holds a log that ends under the "
            "name `Results-comparator-collect`, so the timeline has that name twice: exit 143, then exit 0. The "
            "start times tell them apart.",
            "None of these touches a verdict. They are listed because a reader who checks the record will meet them.",
        ]),
        ("What was not read, and what this cannot show", "grey", [
            f"**The scripts** ({len(r['scripts'])} linked, {num(sum(s['lines'] for s in r['scripts']))} lines) are "
            "hashed and counted. Three things are read from them: the machine table of `run.conf`, the prefix "
            "sizes of the two probe scripts, and the divisor of the memory samples. What a script does was not "
            "traced.",
            f"**The build logs** ({num(b['log_first']['lines'])} and {num(b['log_second']['lines'])} lines) are "
            "counted by pattern: failures, panics, warnings, modules built. No message in them was read.",
            "**The solution export** was not fetched again; its hashes are compared with the copy `T1` read. Its "
            "content is not checked here or anywhere in this repository.",
            "**More on the server.** The folders of the record hold files the page does not link: the inputs, the "
            "network state read back after each cut, the probes' output. They are not read, so the prefix "
            "result in band 3 stays the page's word.",
            "**The companion procedure page** is linked from `F1`, not drawn.",
            "**That a log is genuine.** A file on the page's server says what a tool wrote. That the tool ran, on "
            "that machine, on that export, is the page's account; the hashes here show only that the files "
            "agree with each other and with what this repository holds.",
        ]),
    ]
    hc = max(c.card(0, 0, cw, t, bb, a, draw=False, size=13.5) for t, a, bb in cards)
    for i, (t, a, bb) in enumerate(cards):
        c.card(X0 + i * (cw + G), y, cw, t, bb, a, h=hc, size=13.5)
    c.ymax = max(c.ymax, y + hc)
    return c
