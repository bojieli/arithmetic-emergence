#!/bin/sh
set -eu
cd "$(dirname "$0")"
for i in protocol contact beat gradient combined;do shasum -a 256 -c "$i.sha256";done
python3 -B run.py > result.txt
python3 -B stats.py > stats.txt
python3 -B contact.py > contact.txt
python3 -B continuum_test.py > continuum.txt
for i in beat beatscore gradient combined; do python3 -B "$i.py" > "$i.txt";done
python3 -B summarize.py > summary.txt
