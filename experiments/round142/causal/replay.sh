#!/bin/sh
set -eu
cd "$(dirname "$0")"
for n in protocol extension; do shasum -a 256 -c "$n.sha256"; done
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp *.py base.cpp tile.inc helpers.txt old.json "$tmp/"
(cd "$tmp"; python3 build.py)
cmp wave.cpp "$tmp/wave.cpp"
if [ "${1:-}" = --score ]; then
  cp results.json more.json "$tmp/"
else
  (cd "$tmp"; python3 run.py && python3 run.py more)
  for f in results.json more.json; do cmp "$f" "$tmp/$f"; done
fi
(cd "$tmp"; python3 score.py > score.log && python3 audit.py)
cmp summary.json "$tmp/summary.json"
echo 'Summary reproduced.'
