set -eu
cd "$(dirname "$0")"
d=$(cat arithhost)
ssh cloudml "cd $d;cat >period.py" <period.py
ssh cloudml "cd $d;export OPENBLAS_NUM_THREADS=1;for n in \$(seq 4 31);do nohup python3 period.py \$n >period\$n.log 2>&1 </dev/null & done"
