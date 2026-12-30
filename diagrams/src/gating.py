"""What T33 and T34 share: the gates of lean-gates.json with their files, and how a quoted block is drawn."""
import hashlib
import re

import gln
import lib
from gln import num

KIND_WORDS = [("def", "definitions"), ("inductive", "inductive types"), ("ctor", "constructors"),
              ("recursor", "recursors"), ("opaque", "opaque constants"), ("axiom", "axioms"),
              ("thm", "theorems, by their statements")]


def digest(lines):
    return hashlib.sha256("\n".join(lines).encode()).hexdigest()[:12]


def word(name):
    """A pattern for the last part of a name as a word of a text."""
    return re.compile(r"(?<![\w'.])(?:[\w']+\.)*" + re.escape(name.split(".")[-1]) + r"(?![\w'])")


def where(A):
    """The file of each gate of the chains, and the least and most it stands before over the theorems."""
    at, before = {}, {}
    for tr in A["traces"].values():
        for c in tr["gates"]["chain"]:
            at[c["name"]] = c["where"]
            before.setdefault(c["name"], []).append(c["gates"])
    return at, {k: (min(v), max(v)) for k, v in before.items()}


def stands_before(rng):
    return num(rng[0]) if rng[0] == rng[1] else f"{num(rng[0])} to {num(rng[1])}"


def to_state(s):
    """The sentence of what it takes to state a gate."""
    kinds = ", ".join(f"{num(s['project_by_kind'][k])} {w}" for k, w in KIND_WORDS if s["project_by_kind"].get(k))
    proj = f"{num(s['project'])} of the project ({kinds})" if s["project"] else "none of the project"
    return (f"To state it: {num(s['all'])} declarations, {proj} and {num(s['library'])} of the library, "
            f"{s['depth']} steps deep.")


def quote(c, x, y, path, line, lines, maxw, size=12.5, lead=19, color="ink"):
    """Lines of a file in the code face, each cut to maxw and linked to its line of the file. Returns the height."""
    for k, ln in enumerate(lines):
        text = gln.fit(ln.replace("\t", "  "), maxw, size)
        ind = len(text) - len(text.lstrip(" "))
        if text.strip():
            c.add(lib.render_line(x + lib.width(" " * ind, size, "m"), y + k * lead,
                                  [(text.lstrip(" "), "m", "@" + gln.url(path, line + k))], size, color))
    return len(lines) * lead


def well(c, x, y, w, n, lead=19):
    """The box a quotation of n lines sits in; the first baseline is y + 16."""
    c.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{n * lead + 8:.1f}" rx="4" '
          f'{lib.fs("bg", "line")} stroke-width="1"/>', y + n * lead + 8)
    return n * lead + 8
