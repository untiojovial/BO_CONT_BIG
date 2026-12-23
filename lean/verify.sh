#!/bin/bash
# Build the library, then check that no proof is missing and that the headline theorems use only the three standard axioms.
# CLEAN=1 rebuilds HerglotzOR from scratch (Mathlib is kept).
set -euo pipefail
cd "$(dirname "$0")"
[ -n "${CLEAN:-}" ] && rm -rf .lake/build
log=$(mktemp); trap 'rm -f "$log"' EXIT
lake build 2>&1 | tee "$log" | grep -v "Replayed" || true
grep -q "Build completed successfully" "$log" || { echo "FAIL: build"; exit 1; }
if grep -rnwE "sorry|admit|axiom|native_decide|implemented_by|unsafe" HerglotzOR HerglotzOR.lean; then echo "FAIL: forbidden word"; exit 1; fi
if grep -E "declaration uses 'sorry'|warning:" "$log"; then echo "FAIL: warning"; exit 1; fi
want=$(grep -c "^#print axioms" HerglotzOR/Axioms.lean)
got=$(grep -c "depends on axioms: \[propext, Classical.choice, Quot.sound\]$" "$log" || true)
[ "$want" = "$got" ] || { echo "FAIL: $got of $want theorems have the expected axioms"; exit 1; }
echo "OK: $got theorems, axioms propext, Classical.choice, Quot.sound"
# record which sources were verified; paper/quality_gate.py notices later changes
sha=$((LC_ALL=C; export LC_ALL; cat HerglotzOR.lean HerglotzOR/*.lean lakefile.toml lake-manifest.json lean-toolchain) | sha256sum | cut -d" " -f1)
printf '{"sha256": "%s", "theorems": %s, "axioms": ["propext", "Classical.choice", "Quot.sound"]}\n' "$sha" "$got" > VERIFIED.json
