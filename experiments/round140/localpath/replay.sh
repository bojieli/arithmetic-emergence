#!/bin/sh
set -eu
cd "$(dirname "$0")"
for n in protocol extension offset; do shasum -a 256 -c "$n.sha256"; done
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp *.py base.cpp tile.inc flow.inc "$tmp/"
if [ "${1:-}" = --score ]; then
  cp results.json extended.json "$tmp/"
else
  (cd "$tmp"; python3 build.py && python3 run.py && python3 run.py more && python3 offset.py)
  for f in wave.cpp results.json extended.json offset.json; do cmp "$f" "$tmp/$f"; done
fi
(cd "$tmp"; python3 assess.py > assess.log && python3 audit.py)
cmp summary.json "$tmp/summary.json"
echo "Summary reproduced."
