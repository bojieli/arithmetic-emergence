set -eu
tar cf - mirror.py archive.py score.py retard.py | mier-connect ssh cloudml2 'cd /public-tools/r504; tar xf -; export OPENBLAS_NUM_THREADS=1; python3 archive.py & p=$!; python3 retard.py; python3 mirror.py > mirror.txt; wait "$p"'
mier-connect ssh cloudml2 'cd /public-tools/r504; tar cf - compact retarded.csv log1 log2 mirror.txt revlog1 revlog2'|tar xf -
export OPENBLAS_NUM_THREADS=1
../../round417/relational/.venv/bin/python rescore.py >verify.txt
../../round417/relational/.venv/bin/python compare.py >compare.txt
../../round417/relational/.venv/bin/python rephase.py >rephase.txt
