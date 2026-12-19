set -eu
mier-connect ssh cloudml2 'cd /public-tools/r512/corrected; tar cf - b_*.npz' | tar -C data -xf -
mier-connect ssh cloudml2 'cd /public-tools/r512/corrected; cat log'>log
../../round417/relational/.venv/bin/python analyze.py >summary.txt
../../round417/relational/.venv/bin/python summarize.py >checks.txt
