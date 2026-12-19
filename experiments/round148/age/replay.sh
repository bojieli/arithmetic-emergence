#!/bin/sh
set -eu
cd "$(dirname "$0")"
for n in protocol refinement;do shasum -a 256 -c "$n.sha256"; done
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp *.py centroid.cpp centroid.json common.hpp "$tmp/"
(cd "$tmp"; python3 build.py)
cmp tracker.cpp "$tmp/tracker.cpp"
if [ "${1:-}" = --score ]; then
 cp *.tsv "$tmp/"
else
 (cd "$tmp"; python3 run.py && python3 fine.py)
 for f in *.tsv; do cmp "$tmp/$f" "$f"; done
fi
(cd "$tmp"; python3 analyze.py > metrics.log && python3 digest.py)
cmp results.json "$tmp/results.json"
echo 'Results reproduced.'
