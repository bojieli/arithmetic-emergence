set -eu
tar cf -  archive.py score.py retard.py | mier-connect ssh cloudml2 'cd /public-tools/r509; tar xf -; export OPENBLAS_NUM_THREADS=1; python3 archive.py & p=$!; python3 retard.py; wait "$p"'
mier-connect ssh cloudml2 'cd /public-tools/r509; tar cf - compact retarded.csv log1 log2'|tar xf -
export OPENBLAS_NUM_THREADS=1
../../round417/relational/.venv/bin/python rescore.py >verify.txt
../../round417/relational/.venv/bin/python rephase.py >rephase.txt
../../round417/relational/.venv/bin/python compare.py >compare.txt
../../round417/relational/.venv/bin/python onset.py >onset.txt
../../round417/relational/.venv/bin/python windows.py
