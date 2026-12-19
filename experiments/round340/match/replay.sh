#!/bin/sh
set -eu
cd "$(dirname "$0")"
for i in protocol speed stability; do shasum -a 256 -c "$i.sha256"; done
python3 -B original.py > raw.txt
python3 -B stats.py raw.txt > initial.txt
python3 -B stale.py > stale.txt
python3 -B match.py > speed.txt
python3 -B score.py > scores.txt
python3 -B validate.py > validation.txt
cat validation.txt
