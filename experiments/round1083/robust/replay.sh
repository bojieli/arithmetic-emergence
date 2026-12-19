#!/bin/bash
set -eu
py=../../round408/clocks/.venv/bin/python
mkdir -p private locked draw
"$py" fixtures.py
sha256sum -c freeze.sha256
"$py" generate.py "$@"
"$py" decide.py
sha256sum locked/*.npy >decisions.sha256
"$py" decode.py
cp private/seed seed.txt
sha256sum outcomes.csv adversary.csv seed.txt decisions.sha256 >reveal.sha256
