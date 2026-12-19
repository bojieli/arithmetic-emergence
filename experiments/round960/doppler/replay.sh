#!/bin/bash
set -eu
py=../../round408/clocks/.venv/bin/python
if [ "${1:-}" = full ]; then
 for g in 80 48 2000; do sh both.sh 1 .125 "$g"; done
 sh both.sh 1 .0625 80
 sh both.sh 2 .125 80
 sh mono.sh
 sh born.sh
fi
"$py" score.py 1 .125 80 >primary.txt
"$py" score.py 2 .125 80 >coarse.txt
"$py" score.py 1 .0625 80 >half.txt
"$py" table.py >table.txt
"$py" summary.py >summary.txt
