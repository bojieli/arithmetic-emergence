#!/bin/sh
set -eu
cd "$(dirname "$0")"
for n in protocol timing mark;do shasum -a 256 -c "$n.sha256"; done
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp *.py base.cpp read.inc "$tmp/"
(cd "$tmp"; python3 build.py)
cmp wave.cpp "$tmp/wave.cpp"
if [ "${1:-}" = --score ];then
 cp run*.gz "$tmp/"
else
 (cd "$tmp"; python3 run.py)
 for f in symmetry.json marks.json run*.gz; do cmp "$tmp/$f" "$f"; done
fi
(cd "$tmp"; python3 score.py > score.log && python3 blind.py > blind.log && tail -30 score.log && cat blind.log)
for f in summary.json blind.json; do cmp "$tmp/$f" "$f"; done
echo 'Summaries reproduced.'
