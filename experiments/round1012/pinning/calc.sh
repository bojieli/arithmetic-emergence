#!/bin/bash
set -eu
py=../../round408/clocks/.venv/bin/python
for n in 969 990 985; do "$py" first.py "$n" & done
wait
