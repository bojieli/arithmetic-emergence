set -eu
cd "$(dirname "$0")"
d=$(cat host)
ssh cloudml "cd $d;cat >neutral.py" <neutral.py
ssh cloudml "cd $d;export OPENBLAS_NUM_THREADS=1; for seed in 0 1;do for sub in 0 1;do for a in 1 .25;do for lin in 0;do if test \$seed\$sub\$lin = 000 || { test \$lin = 1 && test \$a = .25; };then continue;fi; nohup python3 neutral.py 32 0 .0625 18 \$a \$seed \$sub \$lin >neutral_\${seed}\${sub}\${lin}_\$a.out 2>&1 </dev/null & done;done;done;done"
