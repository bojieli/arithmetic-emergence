set -eu
cat focus.py|ssh cloudml3 'cd /public-tools/r478; cat >focus.py; OPENBLAS_NUM_THREADS=1 python3 focus.py|tee focus.log'
sed 's/q\*\.txt/v*.txt/' score.py|ssh cloudml3 'cd /public-tools/r478; OPENBLAS_NUM_THREADS=1 python3 -' >focus.txt
