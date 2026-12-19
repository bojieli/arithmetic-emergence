#!/bin/sh
set -eu
cd "$(dirname "$0")"
for i in protocol rank weights;do shasum -a 256 -c "$i.sha256";done
for i in emit soft rank refined moving denom stable weights verify finite;do python3 -B "$i.py" > "$i.txt";done
python3 -B score.py > scores.txt
cat scores.txt
