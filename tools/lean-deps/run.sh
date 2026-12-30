#!/bin/bash
# run.sh DATA_DIR CHECKOUT: from the downloaded export to diagrams/src/lean-uses.json. See README.md.
set -e
D="$1"; CHECKOUT="$2"; HERE="$(cd "$(dirname "$0")" && pwd)"; ROOT="$(cd "$HERE/../.." && pwd)"
Z="$D/Results-solution.ndjson.zst"
cc -O2 -Wall -Wextra -o "$D/refs" "$HERE/refs.c"
shasum -a 256 "$Z" | cut -d' ' -f1 > "$D/compressed.sha256"
mkdir -p "$D/index"
zstd -dc --long=31 "$Z" | tee >(shasum -a 256 | cut -d' ' -f1 > "$D/uncompressed.sha256") | "$D/refs" "$D/index" > "$D/refs-counts.json" 2> "$D/refs.log"
sleep 2    # let the hash of the tee'd stream land
python3 "$HERE/declared.py" "$CHECKOUT" "$D/declared.txt" "$D/where.tsv"
python3 "$HERE/meta.py" "$D" "$ROOT/diagrams/src/sutherland.json" > "$D/meta.json"
uv run --no-project --python 3.12 --with numpy python "$HERE/uses.py" "$D/index" "$D/declared.txt" "$CHECKOUT" "$D/meta.json" > "$D/lean-uses.json"
cp "$D/lean-uses.json" "$ROOT/diagrams/src/lean-uses.json"
cc -O2 -Wall -Wextra -o "$D/dom" "$HERE/dom.c"
uv run --no-project --python 3.12 --with numpy python "$HERE/trace.py" "$D/index" "$D/declared.txt" "$D/where.tsv" "$CHECKOUT" "$D/meta.json" "$D/dom" > "$D/lean-traces.json"
cp "$D/lean-traces.json" "$ROOT/diagrams/src/lean-traces.json"
uv run --no-project --python 3.12 --with numpy python "$HERE/gates.py" "$D/index" "$D/declared.txt" "$D/where.tsv" "$CHECKOUT" "$D/lean-traces.json" > "$D/lean-gates.json"
cp "$D/lean-gates.json" "$ROOT/diagrams/src/lean-gates.json"
shasum -a 256 "$ROOT/diagrams/src/lean-uses.json" "$ROOT/diagrams/src/lean-traces.json" "$ROOT/diagrams/src/lean-gates.json"
