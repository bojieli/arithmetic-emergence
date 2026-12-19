set -eu
tar cf - archive.py score.py retard.py | mier-connect ssh cloudml2 'cd /public-tools/r496; tar xf -; export OPENBLAS_NUM_THREADS=1; python3 archive.py & p=$!; python3 score.py; python3 retard.py; wait "$p"'
mier-connect ssh cloudml2 'cd /public-tools/r496; tar cf - compact scores.csv retarded.csv log1 log2 longlog1 longlog2 extralog1 extralog2'|tar xf -
python3 summary.py >summary.txt
