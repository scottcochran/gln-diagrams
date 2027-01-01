#!/usr/bin/env python3
"""Write the notes of a release from the tag, the pins and the manifest.

    python3 tools/release-notes.py TAG pins.json diagrams/manifest.json > notes.md
    python3 tools/release-notes.py --check pins.json diagrams/manifest.json > /dev/null

With --check in place of TAG no tag is read: the notes are written with a placeholder for its message, so that the
posters workflow can run this tool on every push and a derived file with no line in WHAT fails there, not at a tag.

The notes carry what a reader needs to check a citation of a poster (PLAN.md, "Releases"): the tag message, which
opens with the kind of move; the commits the posters read, with links; the derived files with their hashes; one
row per poster with its card and arrow counts, so that what moved between releases can be read without opening the
SVGs; and the workflow run that regenerated and checked the posters at the tag. Standard library only.
"""
import json
import subprocess
import sys

WHAT = {"TREE_SHA256": "sizes and imports of every Lean file of the checkout, by `tools/scan-tree.py`",
        "PAGE_SHA256": "the facts of Sutherland's page, by `tools/read-page.py`",
        "USES_SHA256": "which theorem uses which, read from the solution export by `tools/lean-deps`",
        "TRACE_SHA256": "each theorem followed down the export's references, by `tools/lean-deps/trace.py`",
        "GATES_SHA256": "what each gate's statement is written in, by `tools/lean-deps/gates.py`",
        "LIBRARY_SHA256": "where the library's part is in the library's sources, by `tools/lean-deps/library.py`",
        "READINGS_SHA256": "a second reading of the readings of T45 to T51, by `tools/check-readings.py`",
        "TACTICS_SHA256": "the tactic words of the sources, counted as text by `tools/lean-tactics/tactics.py`",
        "DEPTH_SHA256": "every declaration under the theorems by its distance from them, by "
                        "`tools/lean-deps/depth.py`",
        "RECORD_SHA256": "what the files Sutherland's page links say, by `tools/read-record.py`",
        "CROSSCHECK_SHA256": "the export's references beside the graph gln-proof-forensics publishes, by "
                             "`tools/lean-deps/crosscheck.py`",
        "REACH_SHA256": "which theorems reach three named declarations, and how, by `tools/lean-deps/reach.py`"}


def main(tag, pins_path, manifest_path):
    pins = json.load(open(pins_path, encoding="utf-8"))
    missing = sorted(set(pins["derived"]) - set(WHAT))
    if missing:
        sys.exit(f"release-notes: no line in WHAT for {missing}: say what each derived file is")
    if tag == "--check":
        message = "(the tag's message)"
    else:
        message = subprocess.run(["git", "tag", "-l", "--format=%(contents)", tag], capture_output=True,
                                 text=True, check=True).stdout.strip()
        if not message:
            sys.exit(f"release-notes: the tag {tag} has no message here")
    out = [message, ""]
    src, chk = pins["source"], pins["checked"]
    out += ["## The sources", "", "| Pin | Value |", "|---|---|"]
    out.append(f"| The proofs, {src['repository']} (`GLN_COMMIT`) | [{src['commit'][:12]}]({src['url']}) |")
    out.append(f"| The commit [the page]({chk['page']}) says was built and checked (`CHECKED_COMMIT`) | "
               f"[{chk['commit'][:12]}]({chk['url']}) |")
    for name, d in pins["library"].items():
        out.append(f"| The library, {d['repository']} (`{name}`) | "
                   f"[{d['commit'][:12]}](https://github.com/{d['repository']}/tree/{d['commit']}) |")
    for name, d in pins["derived"].items():
        out.append(f"| `{d['file']}` (`{name}`): {WHAT[name]} | `{d['sha256'][:12]}` |")
    out.append(f"| gln-diagrams | `{tag}`, [{pins['generator']['commit'][:12]}]({pins['generator']['url']}) |")
    out.append("")
    out.append(f"Regenerated with Python {pins['python']}; the generator uses the standard library only. The derived "
               "files were made outside the build and are pinned by hash: the generator checks each against the "
               "sources and does not make it again.")
    out.append("")
    m = json.load(open(manifest_path, encoding="utf-8"))
    out += ["## The posters", "", "| Id | Poster | Cards | Arrows | File |", "|---|---|---:|---:|---|"]
    for k, v in m.items():
        title = v["title"].replace("|", "\\|")
        out.append(f"| {k} | {title} | {v['cards']} | {v['arrows']} | `{v['file']}` |")
    out.append("")
    out += ["## Checking a citation", ""]
    out.append("`SHA256SUMS` covers every asset. A poster's state line, at its foot, names the same commit as the "
               "table above. The posters are SVG only: every browser renders them, and a render to PNG at a legible "
               "width runs to many megabytes a poster, so none is shipped.")
    out.append("")
    out.append(f"The posters were regenerated from the pinned sources and compared byte for byte with the tagged "
               f"commit in workflow run [{pins['run']['id']}]({pins['run']['url']}), which passed before this release "
               "was created.")
    out.append("")
    out.append("No Lean was built or elaborated to draw the posters, and no check of the page was run again. The "
               "readings of T45 to T51 are the posters' own, read a second time by a language model and by no "
               f"mathematician. What the posters quote of {src['repository']}, mathlib4, batteries and Lean stays "
               "under their Apache License 2.0; the posters' own layout, wording and counts are CC BY 4.0 (see "
               "`NOTICE`).")
    print("\n".join(out))


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
