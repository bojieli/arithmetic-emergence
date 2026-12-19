set -eu
cd "$(dirname "$0")"
d=$(cat host)
ssh cloudml "cd $d;cat >neutral.py" <neutral.py
ssh cloudml "cd $d;export OPENBLAS_NUM_THREADS=1; for seed in 0 1;do for sub in 0 1;do nohup python3 neutral.py 32 0 .0625 18 1 \$seed \$sub 1 >corrected_\${seed}\${sub}.out 2>&1 </dev/null & done;done"
