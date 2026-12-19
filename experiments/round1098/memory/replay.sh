#!/bin/bash
set -eu
py=../../round408/clocks/.venv/bin/python
for f in freeze extension match;do sha256sum -c "$f.sha256";done
"$py" score.py >main.log
"$py" diagnostics.py >diagnostics.log
"$py" mechanism.py >mechanism.txt
"$py" more.py >extra.log
"$py" matched_score.py >matched.log
sha256sum -c strict.sha256
"$py" symmetry.py >symmetry.txt
"$py" rigorous.py >rigorous.log
"$py" strict_score.py >strict_score.log
sha256sum -c back.sha256
"$py" back_score.py >back_score.log
