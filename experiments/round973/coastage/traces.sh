#!/bin/sh
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
for tag in weak mixed pure; do
 "$P" -B traces.py "$tag" .5 .0625 1080 &
done
wait
for tag in weak mixed pure; do test -s "finite_$tag.npz"; done
