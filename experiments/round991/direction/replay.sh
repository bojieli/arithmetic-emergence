#!/bin/sh
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
shasum -a 256 -c methods.sha256
for q in l m p;do
 complete=1
 for tag in rest plus minus; do
   for ext in txt npy;do
    if [ ! -s "../../round969/walk/${tag}_${q}200_.04_720_2.${ext}" ];then complete=0; fi
   done
 done
 if [ "$complete" = 0 ];then echo "$q pending"; continue;fi
 for f in analyze geo absolute parity density walk;do "$P" -B "$f.py" "$q";done
done
"$P" -B drift.py > drift.txt
