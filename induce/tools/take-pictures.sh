#!/bin/bash
# Copies take 1's 9 pictures out of the repo under plain names, because Induce tags each
# uploaded picture with its file name ("@vimla-face"). Usage: induce/tools/take-pictures.sh [out-folder]
# It checks that all 9 source pictures exist before it copies anything.
set -euo pipefail
REPO="$(git -C "$(dirname "$0")" rev-parse --show-toplevel 2>/dev/null)" || {
  echo "STOP: this script is not inside the repo, so it cannot find references/. Nothing copied." >&2; exit 1; }
OUT="${1:-$HOME/Desktop/induce-take1}"
NAMES="vimla-face vimla-full gopal-face gopal-full avinash-face avinash-full rashmi-face rashmi-full chowk-dining-room"
src() {  # the repo file behind each upload name
  case "$1" in
    chowk-dining-room) echo "$REPO/references/places/s4-chowk-dining-fix3.jpg" ;;
    *-face) echo "$REPO/references/cast/${1%-face}/face.jpg" ;;
    *-full) echo "$REPO/references/cast/${1%-full}/outfit.jpg" ;;
  esac
}
missing=0
for n in $NAMES; do
  [ -s "$(src "$n")" ] || { echo "MISSING: $(src "$n")" >&2; missing=$((missing+1)); }
done
[ "$missing" -eq 0 ] || { echo "STOP: $missing of the 9 pictures are missing. Nothing copied." >&2; exit 1; }
mkdir -p "$OUT"
for n in $NAMES; do cp "$(src "$n")" "$OUT/$n.jpg"; done
echo "Upload these 9 into Induce Studio (step 14) and Induce Story (step 22), one at a time, in this order:"
for n in $NAMES; do echo "  $OUT/$n.jpg"; done
