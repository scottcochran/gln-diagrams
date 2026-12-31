#!/usr/bin/env python3
"""Read the record Andrew Sutherland's page links and write diagrams/src/page-record.json.

The page (https://math.mit.edu/~drew/gln/) links the files of its run: the machines' timelines, the log of every
check, the build logs, the scripts, the challenge project and the two exports. tools/read-page.py reads the
page's own words; this tool reads what the page links, so that F4 can set one beside the other.

    python3 tools/read-record.py --fetch DIR     # download what the page links into DIR (a new, empty folder)
    python3 tools/read-record.py --dir DIR       # read DIR, report what differs from the committed file
    python3 tools/read-record.py --dir DIR --update

--fetch reads the page first and stops unless it is the page diagrams/src/sutherland.json records (its
page_sha256): a page that changed is re-read with tools/read-page.py before its record is. It downloads every
relative link under record/, challenge/ and exports/ except the solution export (12.2 GB), which tools/lean-deps
already reads; that file's hashes are taken from exports/SHA256SUMS and compared by the build with the hashes
lean-uses.json records of the copy it read.

RULE 1. How the files are read:

  * Every file is hashed, and the file records path, bytes and sha256 of each, so a file that changes on the
    server changes the derived file.
  * A timeline or operator log is a list of lines "TIME text". Each line must match exactly one pattern below; a
    line no pattern reads stops the tool. What is kept is the time and the numbers and names in the line, not
    its words.
  * A check's log is "start TIME", "command: ...", the tool's output, the block written by /usr/bin/time -v and
    "exit=N TIME". The tool, its toolchain and its flags are read from the command; the tool's own messages are
    kept verbatim (they are program output); the 516 "justified by the solution" lines are counted.
  * A build log is read as bytes, line by line: lines that start "error: ", modules lake marks failed, lines
    that contain PANIC and the files the lines naming one give, "declaration uses `sorry`" warnings, modules
    built by the first component of their name, and the last "Build completed successfully (N jobs)".
  * The challenge export is decompressed with the zstd program to count its bytes and hash them. Nothing else in
    it is read.

What this does not do: it does not run a script, a checker or Lean; it does not read the scripts beyond their
size, the machine table of run.conf and the prefix sizes of the two probe scripts; it cannot tell whether a log
is the log of the run it names. The record's folders on the server hold more files than the page links (the
inputs, the network state read back after each cut, the output of the prefix probes, a second check machine's
folder is absent); those are not read. Standard library only, and the zstd program for the one step above.
"""
import hashlib
import json
import pathlib
import re
import subprocess
import sys
import urllib.request

URL = "https://math.mit.edu/~drew/gln/"
SRC = pathlib.Path(__file__).resolve().parent.parent / "diagrams" / "src"
OUT = SRC / "page-record.json"
RULE = 1
NOT_FETCHED = ["exports/Results-solution.ndjson.zst"]
T = r"(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)"


def stop(msg):
    sys.exit(f"read-record: {msg}")


def links(page):
    out = []
    for h in re.findall(r'<a\s[^>]*href="([^"]+)"', page):
        if h.startswith(("record/", "challenge/", "exports/")) and h not in out:
            out.append(h)
    return out


def fetch(dest):
    dest = pathlib.Path(dest)
    if dest.exists() and any(dest.iterdir()):
        stop(f"{dest} is not empty: fetch into a new folder")
    req = urllib.request.Request(URL, headers={"User-Agent": "read-record"})
    with urllib.request.urlopen(req, timeout=60) as r:
        page = r.read().decode("utf-8")
    pinned = json.loads((SRC / "sutherland.json").read_text(encoding="utf-8"))["page_sha256"]
    if hashlib.sha256(page.encode("utf-8")).hexdigest() != pinned:
        stop("the page is not the one sutherland.json records: run tools/read-page.py first")
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "page.html").write_text(page, encoding="utf-8")
    for h in links(page):
        if h in NOT_FETCHED:
            continue
        p = dest / h
        p.parent.mkdir(parents=True, exist_ok=True)
        req = urllib.request.Request(URL + h, headers={"User-Agent": "read-record"})
        with urllib.request.urlopen(req, timeout=600) as r, open(p, "wb") as f:
            while chunk := r.read(1 << 20):
                f.write(chunk)
        print(f"read-record: fetched {h}")
    return 0


def text_of(page):
    """The page's text: scripts, styles and markup removed, so a name in a link's address does not count."""
    t = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", page, flags=re.S)
    return re.sub(r"<[^>]+>", " ", t)


class Lines:
    """A file of "TIME text" lines, each read by exactly one of the patterns given."""

    def __init__(self, name, text, patterns):
        self.name, self.got = name, []
        for n, line in enumerate(text.splitlines(), 1):
            if not line.strip():
                continue
            hits = [(k, m) for k, p in patterns if (m := re.fullmatch(p, line))]
            if len(hits) != 1:
                stop(f"{name} line {n}: {len(hits)} patterns read {line[:120]!r}; read the line and bring the "
                     "patterns up to date")
            self.got.append((hits[0][0], hits[0][1].groups()))

    def all(self, key):
        return [g for k, g in self.got if k == key]

    def one(self, key):
        found = self.all(key)
        if len(found) != 1:
            stop(f"{self.name}: {len(found)} lines of kind {key!r}, expected one")
        return found[0]


NET = r"github\.com (reachable|unreachable), DNS (resolves|does not resolve), 1\.1\.1\.1 (reachable|unreachable), " \
      r"metadata service (reachable|unreachable)"

BUILD_TIMELINE = [
    ("fetch", T + r" fetch start: (\S+) \(PRIVATE-HOSTNAME\), (\d+) cpus, (\d+) GB; challenges: (\S+)"),
    ("source", T + r" source: (\d+) \.lean files, (\d+) other files \(([^)]*)\)"),
    ("net_before", T + r" network before the cut: " + NET),
    ("fetched", T + r" fetched: lake-manifest\.json: unchanged"),
    ("sudo_removed", T + r" sudo removed"),
    ("net_cut", T + r" network: " + NET),
    ("build_start", T + r" build start \(lake build: the default targets of lakefile\.toml\)"),
    ("build_exit", T + r" build exit (\d+): (\d+) sorry warnings, (\d+) errors(?:, (\d+) panics)?"),
    ("failed", T + r" FAILED: (.+)"),
    ("restart", T + r" after the restart the image had restored passwordless sudo \(cloud-init\); self-destruct "
                    r"timer set again \((\d+) h\), then sudo removed again"),
    ("resumed", T + r" resumed after a stop of the machine: network still cut, no sudo"),
    ("patched", T + r" patched: (\S+) line (\d+) deleted: (.+)"),
    ("build_resumed", T + r" build resumed \(lake build, without LEAN_ABORT_ON_PANIC\)"),
    ("disk", T + r" disk: the intermediate build files \(\.lake/build/ir, (\d+) GB; not read by the export\) are "
                 r"being deleted to make room for the export"),
    ("export", T + r" export (\S+) \((\S+)\) exit (\d+): ([0-9a-f]{64}) (\d+) bytes"),
    ("done", T + r" done: (\S+) (\d+) ?"),
]

CHECK_TIMELINE = [
    ("fetch", T + r" fetch start: (\S+) \(PRIVATE-HOSTNAME\), (\d+) cpus, (\d+) GB"),
    ("challenge_files", T + r" challenge files: Challenge\.lean, comparator\.json and Apache-2\.0\.txt match their "
                            r"expected hashes"),
    ("dependencies", T + r" dependencies: (\d+) packages at the revisions of the manifest, unmodified, not built"),
    ("name_list", T + r" name list: names-Results\.txt is exactly the theorems of the author's comparator\.json, "
                      r"the permitted axioms and comparator's built-in constants"),
    ("net_before", T + r" network before the cut: " + NET),
    ("fetched", T + r" fetched"),
    ("timer", T + r" dead-man timer: the machine terminates itself (\d+) h from now"),
    ("sudo_removed", T + r" sudo removed"),
    ("net_cut", T + r" network: " + NET),
    ("build_start", T + r" build start \(challenge Results; Mathlib and its dependencies from source\)"),
    ("build_exit", T + r" challenge build exit (\d+)"),
    ("compiled", T + r" compiled from source: (.+) modules; no prebuilt build archive"),
    ("build_counts", T + r" challenge build: (\d+) sorry warnings, (\d+) errors, (\d+) panics"),
    ("exit", T + r" (Results-[\w.\-]+) exit=(\d+)"),
    ("prepared", T + r" prepared: Results-challenge-export exit (\d+); Results-challenge\.ndjson (\d+) bytes"),
    ("solution", T + r" solution export: Results-solution\.ndjson\.zst and Results-solution\.ndjson \((\d+) bytes\) "
                     r"match the hashes recorded on the build machine"),
    ("again_env", T + r" comparator again, with (\w+=\d+) \(the first run goes on\)"),
    ("stopped", T + r" the second comparator \(started (\d\d:\d\d), exit (\d+)\) was stopped by the operator: .+; "
                    r"not a verdict"),
    ("again_wrapper", T + r" comparator again, its kernel with (\w+=\d+) through a wrapper for bwrap \(the first "
                          r"run goes on\)"),
    ("first_ends", T + r" the first comparator \(stock allocator setting, started 28 Dec, its kernel still "
                       r"running\) ends with this machine, without a verdict; the same check runs on the machine "
                       r"(\S+)"),
]

OPERATOR = [
    ("up", T + r" ([\w\-]+): up: i-[0-9a-f]+ (\S+) (spot|on-demand) ami-[0-9a-f]+ [A-Z0-9\-]+ \(.+\)"),
    ("cut", T + r" ([\w\-]+): network cut: network ACL allows .+ and denies the rest; outbound rules 0, DNS "
                r"support False, metadata service disabled"),
    ("refused", T + r" ([\w\-]+): ([a-z0-9\-]+): aws: \[ERROR\]: An error occurred \(InsufficientInstanceCapacity\).*"),
    ("no_capacity", T + r" ([\w\-]+): no capacity"),
    ("net_deleted", T + r" ([\w\-]+): network deleted"),
    ("terminated", T + r" ([\w\-]+): terminated i-[0-9a-f]+"),
    ("disk", T + r" ([\w\-]+): disk: 0 volumes of this machine left \(it is deleted with the machine\)"),
]

OPERATOR_VM = [
    ("role", T + r" operator: IAM role \S+ \(operator-policy\.json\) and its instance profile created"),
    ("up", T + r" operator: up: i-[0-9a-f]+ (\S+) (spot|on-demand) ami-[0-9a-f]+ [A-Z0-9\-]+ \(.+\)"),
    ("copied_to", T + r" operator: copied to it: (.+)"),
    ("copied_from", T + r" operator: record copied from it"),
    ("terminated", T + r" operator: terminated i-[0-9a-f]+"),
    ("disk", T + r" operator: disk: 0 volumes of the operator machine left \(it is deleted with the machine\)"),
    ("net_deleted", T + r" operator: network deleted"),
    ("key_deleted", T + r" operator: key pair \S+ deleted"),
    ("role_deleted", T + r" operator: IAM role \S+ deleted"),
    ("key2_deleted", T + r" operator: key pair \S+ in (\S+) \(registered there for the build machine (\S+)\) "
                         r"deleted"),
]

TOOLS = [("lake comparator", "comparator"), ("/con-leche", "con-leche"), ("/con-ron", "con-ron"),
         ("/nanoda_bin", "nanoda"), ("/leanchecker-paranoid", "leanchecker-paranoid"),
         ("/lean4export", "lean4export")]


def seconds(s):
    """/usr/bin/time's elapsed time, h:mm:ss or m:ss with or without hundredths, in whole seconds."""
    parts = s.split(":")
    sec = float(parts[-1]) + 60 * int(parts[-2]) + (3600 * int(parts[-3]) if len(parts) == 3 else 0)
    return int(sec)


def read_log(name, text):
    lines = text.split("\n")
    m0, m1 = re.fullmatch(r"start " + T, lines[0]), re.fullmatch(r"command: (.*)", lines[1])
    if not m0 or not m1:
        stop(f"{name}: no start and command lines")
    cmd = m1.group(1)
    tools = [t for key, t in TOOLS if key in cmd]
    if len(tools) != 1:
        stop(f"{name}: {len(tools)} tools named in its command")
    chains = sorted(set(re.findall(r"lean4---(v[\w.\-]+?)/bin", cmd)))
    d = {"start": m0.group(1), "tool": tools[0], "toolchain": chains[0] if len(chains) == 1 else None,
         "compare": " --compare " in cmd, "jobs": int(j.group(1)) if (j := re.search(r"--jobs=(\d+)", cmd)) else None,
         "env": sorted(set(re.findall(r"\b(MIMALLOC_\w+=\d+)", cmd))), "wrapper": "bwrap.real" in cmd,
         "sandbox": "/sb.sh " in cmd}
    try:
        timed = next(i for i, x in enumerate(lines) if x.startswith("\tCommand being timed:"))
    except StopIteration:
        timed = None
    out = [x for x in lines[2:timed] if x.strip()]
    justified = [x for x in out if re.fullmatch(r"con-leche: \w+ \S+ justified by the solution", x)]
    d["justified"] = len(justified)
    d["justified_kinds"] = sorted(set(x.split()[1] for x in justified))
    d["messages"] = [x.strip() for x in out if x not in justified and x.strip() != "(--verified)"
                     and not x.startswith("con-leche: stats:")]
    d["peak_rss_gib"] = sorted(set(float(x) for x in re.findall(r"stats: peak RSS ([\d.]+) GiB", text)))
    d["accepted"] = [int(x) for x in re.findall(r"accepted (\d+) declarations", text)]
    d["axioms_justified"] = int(a.group(1)) if (a := re.search(r"(\d+) axioms justified by the solution", text)) else None
    if timed is None:
        d.update(elapsed=None, max_rss_kb=None, exit=None, end=None, time_exit=None, logged_as=None)
        if len(lines) > 2 + len(out) + 1:
            stop(f"{name}: lines after the output of a log with no end")
        return d
    block = "\n".join(lines[timed:])
    e = re.search(r"Elapsed \(wall clock\) time \(h:mm:ss or m:ss\): ([\d:.]+)", block)
    r = re.search(r"Maximum resident set size \(kbytes\): (\d+)", block)
    s = re.search(r"\tExit status: (\d+)", block)
    x = re.search(r"\nexit=(\d+) " + T + r"\n" + T + r" (\S+) exit=(\d+)\n?$", block)
    if not (e and r and s and x):
        stop(f"{name}: the block written by time, or the exit line, is not as expected")
    if x.group(1) != x.group(5) or x.group(2) != x.group(3):
        stop(f"{name}: its two exit lines differ")
    d.update(logged_as=x.group(4), elapsed=seconds(e.group(1)), max_rss_kb=int(r.group(1)), exit=int(x.group(1)), end=x.group(2),
             time_exit=int(s.group(1)))
    return d


def read_build_log(path):
    d = {"lines": 0, "error_lines": 0, "failed": [], "panic_lines": 0, "panic_files": [], "sorry_warnings": 0,
         "built": {}, "completed_jobs": None}
    with open(path, "rb") as f:
        for raw in f:
            d["lines"] += 1
            if raw.startswith(b"error: "):
                d["error_lines"] += 1
            if raw.startswith("✖ ".encode()):
                m = re.match(rb"\S+ \[\d+/\d+\] Building (\S+)", raw)
                d["failed"].append(m.group(1).decode())
            if b"PANIC" in raw:
                d["panic_lines"] += 1
                if m := re.match(rb"info: (\S+?\.lean):\d+:\d+: PANIC", raw):
                    if m.group(1).decode() not in d["panic_files"]:
                        d["panic_files"].append(m.group(1).decode())
            if b"declaration uses `sorry`" in raw or b"declaration uses 'sorry'" in raw:
                d["sorry_warnings"] += 1
            if m := re.search(rb"\] Built ([A-Za-z0-9_]+)([. ])", raw):
                k = d["built"].setdefault(m.group(1).decode(), [0, 0])
                k[0 if m.group(2) == b"." else 1] += 1
            if m := re.match(rb"Build completed successfully \((\d+) jobs\)\.", raw):
                d["completed_jobs"] = int(m.group(1))
    d["failed"].sort()
    d["panic_files"].sort()
    d["built"] = {k: {"modules": v[0], "root": v[1]} for k, v in sorted(d["built"].items())}
    return d


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while chunk := f.read(1 << 20):
            h.update(chunk)
    return h.hexdigest()


def unzstd(path):
    try:
        p = subprocess.Popen(["zstd", "-dc", str(path)], stdout=subprocess.PIPE)
    except FileNotFoundError:
        stop("the zstd program is needed to hash the challenge export uncompressed")
    h, n = hashlib.sha256(), 0
    while chunk := p.stdout.read(1 << 20):
        h.update(chunk)
        n += len(chunk)
    if p.wait() != 0:
        stop(f"zstd failed on {path}")
    return {"bytes": n, "sha256": h.hexdigest()}


def read(root):
    root = pathlib.Path(root)
    page = (root / "page.html").read_text(encoding="utf-8")
    want = [h for h in links(page) if h not in NOT_FETCHED]
    have = sorted(str(p.relative_to(root)) for p in root.rglob("*") if p.is_file() and p.name != "page.html")
    if sorted(want) != have:
        stop(f"the folder and the page's links differ: {sorted(set(want) ^ set(have))}")

    def text(rel):
        return (root / rel).read_text(encoding="utf-8")

    d = {"about": {"url": URL, "rule": RULE, "page_sha256": hashlib.sha256(page.encode("utf-8")).hexdigest(),
                   "not_fetched": NOT_FETCHED},
         "files": [{"path": h, "bytes": (root / h).stat().st_size, "sha256": sha(root / h)} for h in sorted(want)]}

    # the machines: the operator's log, the zones, the machine table of run.conf
    op = Lines("operator-log.txt", text("record/operator/operator-log.txt"), OPERATOR)
    table = re.search(r'MACHINES="\n(.*?)"', text("record/scripts/run.conf"), flags=re.S).group(1)
    conf = {r.split()[0]: {"type": r.split()[2], "market": r.split()[3]} for r in table.strip().split("\n")}
    zones = {r.split("\t")[0]: {"state": r.split("\t")[2], "zone": r.split("\t")[3], "type": r.split("\t")[5]}
             for r in text("record/operator/zones.txt").strip().split("\n")}
    machines = {}
    for name in sorted(set(g[1] for _, g in op.got)):
        ups = [g for g in op.all("up") if g[1] == name]
        m = {"up": [g[0] for g in ups], "type": sorted(set(g[2] for g in ups)),
             "market": sorted(set(g[3] for g in ups)),
             "cut": [g[0] for g in op.all("cut") if g[1] == name],
             "terminated": [g[0] for g in op.all("terminated") if g[1] == name],
             "refused": len([g for g in op.all("refused") if g[1] == name]),
             "no_capacity": len([g for g in op.all("no_capacity") if g[1] == name]),
             "run_conf": conf.get(name), "zones": zones.get(name)}
        machines[name] = m
    if set(conf) != set(machines):
        stop(f"run.conf and operator-log.txt name different machines: {sorted(set(conf) ^ set(machines))}")
    d["machines"] = machines
    d["page_names"] = {name: len(re.findall(r"(?<![\w\-/])" + re.escape(name) + r"(?![\w\-])", text_of(page)))
                       for name in sorted(machines)}
    ov = Lines("operator-vm-log.txt", text("record/operator/operator-vm-log.txt"), OPERATOR_VM)
    d["operator"] = {"role": ov.one("role")[0], "up": ov.one("up")[0], "type": ov.one("up")[1],
                     "copied_to": ov.one("copied_to")[1].split(), "copied_to_at": ov.one("copied_to")[0], "copied_from": [g[0] for g in ov.all("copied_from")],
                     "terminated": ov.one("terminated")[0], "last": ov.got[-1][1][0], "zones": zones.get("operator")}

    # the build machine
    bt = Lines("build timeline", text("record/build-gln3/final/timeline.txt"), BUILD_TIMELINE)
    exits = bt.all("build_exit")
    if len(exits) != 2:
        stop("the build timeline does not have two build exits")
    ex = bt.one("export")
    patch = (root / "record/build-gln3/final/patch/patch.diff").read_bytes().split(b"\n")
    d["build"] = {
        "machine": bt.one("fetch")[1], "cpus": int(bt.one("fetch")[2]), "memory_gb": int(bt.one("fetch")[3]),
        "start": bt.one("fetch")[0], "lean_files": int(bt.one("source")[1]), "other_files": bt.one("source")[3].split(),
        "net_before": list(bt.one("net_before")[1:]), "net_cut": list(bt.one("net_cut")[1:]),
        "cut": bt.one("net_cut")[0], "build_start": bt.one("build_start")[0],
        "passes": [{"exit_time": e[0], "exit": int(e[1]), "sorry": int(e[2]), "errors": int(e[3]),
                    "panics": int(e[4]) if e[4] is not None else None} for e in exits],
        "failed": [list(g) for g in bt.all("failed")], "resumed": bt.one("build_resumed")[0],
        "patched": [{"file": g[1], "line": int(g[2]), "text": g[3]} for g in bt.all("patched")],
        "deleted_gb": int(bt.one("disk")[1]),
        "export": {"time": ex[0], "name": ex[1], "module": ex[2], "exit": int(ex[3]), "sha256": ex[4],
                   "bytes": int(ex[5])},
        "done": bt.one("done")[0],
        "patch": {"files": sum(1 for x in patch if x.startswith(b"--- ")),
                  "removed": sum(1 for x in patch if x.startswith(b"-") and not x.startswith(b"--- ")),
                  "added": sum(1 for x in patch if x.startswith(b"+") and not x.startswith(b"+++ "))},
        "log_first": read_build_log(root / "record/build-gln3/build.log"),
        "log_second": read_build_log(root / "record/build-gln3/final/build2.log"),
    }

    # the check machine
    ct = Lines("check timeline", text("record/check-gln/timeline.txt"), CHECK_TIMELINE)
    compiled = {}
    for part in ct.one("compiled")[1].split(", "):
        k, v = part.split()
        compiled[k] = int(v)
    nets = ct.all("net_cut")
    d["check"] = {
        "machine": ct.one("fetch")[1], "cpus": int(ct.one("fetch")[2]), "memory_gb": int(ct.one("fetch")[3]),
        "start": ct.one("fetch")[0], "packages": int(ct.one("dependencies")[1]),
        "timer_hours": int(ct.one("timer")[1]), "net_before": list(ct.one("net_before")[1:]),
        "net_cut": [list(g[1:]) for g in nets], "cut": nets[0][0], "build_start": ct.one("build_start")[0],
        "build_exit": {"time": ct.one("build_exit")[0], "exit": int(ct.one("build_exit")[1])},
        "compiled": compiled,
        "build_counts": dict(zip(("sorry", "errors", "panics"), map(int, ct.one("build_counts")[1:]))),
        "challenge_export_bytes": int(ct.one("prepared")[2]), "solution_bytes": int(ct.one("solution")[1]),
        "solution_matched": ct.one("solution")[0],
        "exits": [{"time": g[0], "name": g[1], "exit": int(g[2])} for g in ct.all("exit")],
        "again_env": {"time": ct.one("again_env")[0], "setting": ct.one("again_env")[1]},
        "stopped": {"time": ct.one("stopped")[0], "exit": int(ct.one("stopped")[2])},
        "again_wrapper": {"time": ct.one("again_wrapper")[0], "setting": ct.one("again_wrapper")[1]},
        "first_ends": {"time": ct.one("first_ends")[0], "continues_on": ct.one("first_ends")[1]},
        "challenge_log": read_build_log(root / "record/check-gln/challenge-build.log"),
    }

    # the checks' logs
    logs = {}
    for h in want:
        if m := re.fullmatch(r"record/check-gln/(Results-[\w.\-]+)/log", h):
            logs[m.group(1)] = read_log(m.group(1), text(h))
    d["logs"] = logs

    # memory, every five minutes
    cols = ["available", "comparator's kernel", "leanchecker-paranoid", "nanoda", "con-leche", "con-ron"]
    mem = {"columns": cols, "times": [], "values": []}
    pat = T + r" available (\d+) GB; " + "; ".join(re.escape(c) + r" (\d+|-) GB" for c in cols[1:])
    for n, line in enumerate(text("record/check-gln/memory.txt").splitlines(), 1):
        m = re.fullmatch(pat, line)
        if not m:
            stop(f"memory.txt line {n} is not as expected")
        mem["times"].append(m.group(1))
        mem["values"].append([None if v == "-" else int(v) for v in m.groups()[1:]])
    # the unit: check-vm.sh writes "GB" for kilobytes divided by this number
    div = re.findall(r"print int\(s/(\d+)\)\}' \|\| echo -; \}", text("record/scripts/check-vm.sh"))
    if len(div) != 1:
        stop("check-vm.sh: the function that sizes a process is not as expected")
    mem["kb_per_unit"] = int(div[0])
    d["memory"] = mem

    # environments, packages, hashes
    env = {}
    for which in ("build-gln3", "check-gln"):
        e = text(f"record/{which}/env.txt")
        env[which] = {"lean": [list(x) for x in re.findall(r"Lean \(version ([\d.\-rc]+), \S+, commit ([0-9a-f]{40}), Release\)", e)],
                      "os": re.search(r'PRETTY_NAME="([^"]+)"', e).group(1),
                      "cpu": re.search(r"Model name:\s+(.+)", e).group(1).strip(),
                      "cpus": int(re.search(r"\nCPU\(s\):\s+(\d+)", e).group(1))}
    d["env"] = env
    d["packages"] = []
    for line in text("record/check-gln/packages.txt").strip().split("\n"):
        m = re.fullmatch(r"(\S+) (\S+) ([0-9a-f]{40}) clean not built ok", line)
        if not m:
            stop(f"packages.txt: {line!r} is not as expected")
        d["packages"].append({"name": m.group(1), "url": m.group(2), "rev": m.group(3)})
    manifest = json.loads(text("challenge/lake-manifest.json"))
    d["manifest"] = sorted([{"name": p["name"], "rev": p["rev"]} for p in manifest["packages"]], key=lambda p: p["name"])
    d["toolchain"] = text("challenge/lean-toolchain").strip()
    sums = {}
    for line in text("exports/SHA256SUMS").strip().split("\n"):
        h, n = line.split()
        sums[n] = h
    d["sha256sums"] = sums
    d["challenge_export"] = unzstd(root / "exports/Results-challenge.ndjson.zst")
    posted = {f["path"]: f["sha256"] for f in d["files"]}
    d["hash_list"] = []
    for line in text("record/operator/operator-files.sha256").strip().split("\n"):
        h, n = line.split()
        n = n.removeprefix("./")
        twin = f"record/scripts/{n}"
        d["hash_list"].append({"name": n, "sha256": h, "posted": twin if twin in posted else None,
                               "same": (posted[twin] == h) if twin in posted else None})
    comparator = json.loads(text("challenge/comparator.json"))
    names = text("challenge/names-Results.txt").split("\n")
    names = names[:-1] if names[-1] == "" else names
    listed = set(names)
    d["names"] = {"lines": len(names), "distinct": len(listed), "theorems": len(comparator["theorem_names"]),
                  "theorems_listed": len(listed & set(comparator["theorem_names"])),
                  "axioms": comparator["permitted_axioms"],
                  "axioms_listed": len(listed & set(comparator["permitted_axioms"])),
                  "others": sorted(listed - set(comparator["theorem_names"]) - set(comparator["permitted_axioms"]))}
    d["comparator_json"] = {"challenge_module": comparator["challenge_module"],
                            "solution_module": comparator["solution_module"],
                            "enable_nanoda": comparator["enable_nanoda"]}
    d["probes"] = {s: [int(x) for x in re.search(r"for n in ([\d ]+); do", text(f"record/scripts/{s}")).group(1).split()]
                   for s in ("probe-vm.sh", "probe2-vm.sh")}
    d["scripts"] = [{"path": f["path"], "lines": text(f["path"]).count("\n")} for f in d["files"]
                    if f["path"].startswith("record/scripts/")]
    d["about"]["files"] = len(d["files"])
    d["about"]["bytes"] = sum(f["bytes"] for f in d["files"])
    return d


def main(argv):
    if "--fetch" in argv:
        return fetch(argv[argv.index("--fetch") + 1])
    if "--dir" not in argv:
        stop("give --fetch DIR or --dir DIR")
    new = json.dumps(read(argv[argv.index("--dir") + 1]), indent=1, ensure_ascii=False, sort_keys=True) + "\n"
    old = OUT.read_text(encoding="utf-8") if OUT.exists() else ""
    digest = hashlib.sha256(new.encode("utf-8")).hexdigest()
    if new == old:
        print(f"read-record: unchanged ({digest})")
        return 0
    if "--update" in argv:
        OUT.write_text(new, encoding="utf-8")
        print(f"read-record: wrote {OUT.name}; set RECORD_SHA256 in diagrams/src/gln.py to\n  {digest}\n"
              "and re-read F4 against the record")
        return 0
    a, b = (json.loads(old) if old else {}), json.loads(new)
    for k in sorted(set(a) | set(b)):
        if a.get(k) != b.get(k):
            print(f"read-record: {k} differs")
    print("read-record: the record no longer says what diagrams/src/page-record.json records; run with --update")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
