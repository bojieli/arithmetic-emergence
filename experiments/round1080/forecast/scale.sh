set -eu
cd "$(dirname "$0")"
py=../../round417/relational/.venv/bin/python
for tag in weak mixed pure; do "$py" run.py "$tag" 1 .0625 2000 240 2 & done
wait
