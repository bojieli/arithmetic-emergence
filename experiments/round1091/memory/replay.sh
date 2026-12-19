#!/bin/bash
set -eu
py=../../round408/clocks/.venv/bin/python
for f in freeze extended sweep last fine;do sha256sum -c "$f.sha256";done
"$py" verify.py >summary.txt
"$py" process.py extra >extra/summary.txt
"$py" process.py sweep >sweep/summary.txt
"$py" post.py >final/summary.txt
"$py" fine_score.py >fine/summary.txt
"$py" levels.py >levels.txt
