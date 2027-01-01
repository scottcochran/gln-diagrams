#!/usr/bin/env python3
"""Write a release's pins.json: the tag, the commits the posters read, every derived file with its hash, the
commit of this repository, the generator's Python, and the workflow run.

    python3 tools/release-pins.py TAG GLN_COMMIT > pins.json

Run by .github/workflows/release.yml, which reads GLN_COMMIT from diagrams/src/gln.py. Every other pin is read
here from the same file, as text. It stops unless the GLN_COMMIT it is given is the one gln.py assigns, and unless
each derived file hashes to its pin, so that a release cannot record a pin or a derived file other than the ones
its posters were drawn from. The commit of this repository and the run come from the workflow's environment
(GITHUB_SHA, GITHUB_RUN_ID, GITHUB_SERVER_URL, GITHUB_REPOSITORY); outside a workflow they are written as "local".
The Pages site serves the file, and its deploy job reads the tag back from it. Standard library only.
"""
import hashlib
import json
import os
import pathlib
import platform
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
PINS = ROOT / "diagrams" / "src" / "gln.py"
DERIVED = {"TREE_SHA256": "gln-tree.json", "PAGE_SHA256": "sutherland.json", "USES_SHA256": "lean-uses.json",
           "TRACE_SHA256": "lean-traces.json", "GATES_SHA256": "lean-gates.json",
           "LIBRARY_SHA256": "lean-library.json", "READINGS_SHA256": "readings-checked.json",
           "TACTICS_SHA256": "lean-tactics.json", "DEPTH_SHA256": "lean-depth.json",
           "RECORD_SHA256": "page-record.json", "CROSSCHECK_SHA256": "lean-crosscheck.json",
           "REACH_SHA256": "lean-reach.json"}
LIBRARY = {"MATHLIB_COMMIT": "leanprover-community/mathlib4", "BATTERIES_COMMIT": "leanprover-community/batteries",
           "LEAN_COMMIT": "leanprover/lean4"}


def pin_of(name, pattern):
    """The value gln.py assigns to `name`, read from its text as the workflows read GLN_COMMIT."""
    m = re.search(rf'^{name} = "({pattern})"', PINS.read_text(encoding="utf-8"), re.M)
    if not m:
        sys.exit(f"release-pins: {PINS.relative_to(ROOT)} assigns no {name}")
    return m.group(1)


def main(tag, pin):
    env = os.environ
    here = (f"{env.get('GITHUB_SERVER_URL', 'https://github.com')}/"
            f"{env.get('GITHUB_REPOSITORY', 'scottcochran/gln-diagrams')}")
    sha, run = env.get("GITHUB_SHA", "local"), env.get("GITHUB_RUN_ID", "local")
    repo = pin_of("REPO", r"[\w.-]+/[\w.-]+")
    if pin != pin_of("GLN_COMMIT", "[0-9a-f]{40}"):
        sys.exit(f"release-pins: given the pin {pin}, {PINS.relative_to(ROOT)} assigns another")
    checked = pin_of("CHECKED_COMMIT", "[0-9a-f]{40}")
    derived = {}
    for name, file in DERIVED.items():
        want = pin_of(name, "[0-9a-f]{64}")
        path = ROOT / "diagrams" / "src" / file
        held = hashlib.sha256(path.read_bytes()).hexdigest()
        if held != want:
            sys.exit(f"release-pins: {path.relative_to(ROOT)} hashes to {held}, {name} is {want}")
        derived[name] = {"sha256": want, "file": path.relative_to(ROOT).as_posix()}
    page = json.loads((ROOT / "diagrams" / "src" / "sutherland.json").read_text(encoding="utf-8"))
    print(json.dumps({
        "tag": tag,
        "source": {"repository": repo, "commit": pin, "url": f"https://github.com/{repo}/tree/{pin}"},
        "checked": {"commit": checked, "url": f"https://github.com/{repo}/tree/{checked}", "page": page["url"]},
        "library": {name: {"repository": r, "commit": pin_of(name, "[0-9a-f]{40}")} for name, r in LIBRARY.items()},
        "derived": derived,
        "generator": {"commit": sha, "url": f"{here}/commit/{sha}"},
        "python": platform.python_version(),
        "run": {"id": run, "url": f"{here}/actions/runs/{run}"},
    }, indent=1))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(*sys.argv[1:])
