#!/bin/sh
set -eu
cd "$(dirname "$0")"
for n in protocol anisotropic held checkpoints;do shasum -a 256 -c "$n.sha256";done
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp *.py common.hpp strict.cpp centroid.cpp axisjobs.json stressjobs.json "$tmp/"
(cd "$tmp"; python3 build.py)
for f in ball.cpp trace.cpp;do cmp "$f" "$tmp/$f";done
if [ "${1:-}" = --score ];then
  cp screen.json axis.json held.json stress.json tracking.tsv "$tmp/"
else
  (cd "$tmp"; python3 run.py > screen.log && python3 run.py axis > axis.log && python3 shortlist.py && python3 run.py held > held.log && python3 checks.py && python3 run.py stress >stress.log)
  for f in screen.json axis.json held.json stress.json tracking.tsv;do cmp "$f" "$tmp/$f";done
fi
(cd "$tmp"; python3 shortlist.py && python3 rank.py held && python3 checkpoint_score.py)
for f in heldjobs.json checkpoints.json;do cmp "$f" "$tmp/$f";done
echo 'Results reproduced.'
