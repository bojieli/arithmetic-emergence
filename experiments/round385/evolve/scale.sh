set -eu
cd "$(dirname "$0")"
d=$(cat host)
ssh cloudml "cd $d;cat >scale.py" <scale.py
ssh cloudml "cd $d;export OPENBLAS_NUM_THREADS=1; for r in 8 16 32; do for a in 1 .25;do nohup python3 scale.py \$r 0 .0625 18 \$a >s_\${r}_\$a.txt 2>&1 </dev/null & done;done;nohup python3 scale.py 16 0 .0625 18 .5 >s_16_.5.txt 2>&1 </dev/null &"
