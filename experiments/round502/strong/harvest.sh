set -eu
tar cf - archive.py stand.py retard.py | mier-connect ssh cloudml2 'cd /public-tools/r502; tar xf -; export OPENBLAS_NUM_THREADS=1; python3 archive.py & p=$!; python3 stand.py >stand.txt; python3 score.py; python3 retard.py; wait "$p"'
mier-connect ssh cloudml2 'cd /public-tools/r502; tar cf - compact stand.txt scores.csv retarded.csv log1 log2 extralog1 extralog2'|tar xf -
python3 checks.py >checks.txt
../../round417/relational/.venv/bin/python rescore.py >verify.txt
