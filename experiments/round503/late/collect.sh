set -eu
for i in 4 5;do (
 scp -O score.py cloudml$i:/public-tools/r503/
 mier-connect ssh cloudml$i -- 'cd /public-tools/r503; export OPENBLAS_NUM_THREADS=1 PYTHONPATH=/public-tools/r488/py; python3 score.py' >out$i.txt
 cat out$i.txt
) & done;wait
