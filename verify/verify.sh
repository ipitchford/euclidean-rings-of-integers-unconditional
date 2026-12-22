#!/usr/bin/env bash
# Replay the numerical illustration of "Euclidean rings of integers and Euclidean ideal
# classes from the Lean-verified extended Riemann hypothesis" (Section 6 of the paper).
# The illustration is not evidence for any theorem; this script only shows that it reproduces.
#
# Usage (from any directory):
#   bash verify/verify.sh quick   # check.py with X = 200000 (well under a second)
#   bash verify/verify.sh full    # quick, then X = 2000000, the figure quoted in the paper
#
# Interpreter: any Python >= 3.8 with the standard library only. Default: python3.
# Override with PYTHON, e.g.  PYTHON=/opt/homebrew/bin/python3.14 bash verify/verify.sh full
# Each run uses -I -B -O (isolated, no bytecode, assertions disabled; check.py has no assert).
# Its output is compared exactly with verify/expected/check-<X>.txt. Timing lines are printed
# by this script only and are not part of any comparison.
set -euo pipefail

mode="${1:-quick}"
case "$mode" in
  quick) sizes="200000" ;;
  full) sizes="200000 2000000" ;;
  *) echo "usage: verify.sh quick|full" >&2; exit 2 ;;
esac

here="$(cd "$(dirname "$0")" && pwd)"
export OMP_NUM_THREADS=1 PYTHONHASHSEED=0
read -r -a py <<< "${PYTHON:-python3}"

out="$(mktemp -d)"
"${py[@]}" -I -B -c 'import sys; print("interpreter:", sys.version.split()[0])'
for x in $sizes; do
  start=$(date +%s)
  if ! "${py[@]}" -I -B -O "$here/check.py" "$x" > "$out/check-$x.txt" 2> "$out/check-$x.err"; then
    echo "FAIL: check.py $x exited nonzero" >&2
    cat "$out/check-$x.txt" "$out/check-$x.err" >&2
    exit 1
  fi
  if ! diff -u "$here/expected/check-$x.txt" "$out/check-$x.txt"; then
    echo "FAIL: check.py $x output differs from expected/check-$x.txt" >&2
    exit 1
  fi
  end=$(date +%s)
  echo "ok  check.py $x  ($((end - start)) s wall)"
done
echo "PASS. All $mode checks reproduced their expected output."
