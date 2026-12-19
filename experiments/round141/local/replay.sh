#!/bin/sh
set -eu
cd "$(dirname "$0")"
for n in protocol double sensitivity; do shasum -a 256 -c "$n.sha256"; done
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp *.py base.cpp flow.inc tile.inc smooth.txt helpers.txt "$tmp/"
(cd "$tmp"; python3 build.py)
cmp wave.cpp "$tmp/wave.cpp"
if [ "${1:-}" = --score ]; then
  cp *results.json "$tmp/"
else
  (cd "$tmp"; python3 run.py && python3 run.py double && python3 run.py holdout)
  for f in results.json doubleresults.json holdoutresults.json; do cmp "$f" "$tmp/$f"; done
fi
(cd "$tmp"; python3 assess.py > assess.log && python3 audit.py && python3 assess.py double > doubleassess.log && python3 audit.py double && python3 sensitivity.py)
for f in summary.json doublesummary.json sensitivity.json; do cmp "$f" "$tmp/$f"; done
echo 'Summaries reproduced.'
