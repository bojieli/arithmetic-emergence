set -eu
cd "$(dirname "$0")"
d=$(cat cloudml)
ssh cloudml "cd $d;cat >batch" <batch
ssh cloudml "cd $d;for gpu in 0 1 2 3;do mu=0;dt=.0625;case \$gpu in 1)mu=1;;2)dt=.03125;;3)mu=1;dt=.03125;;esac;nohup bash batch \$gpu \$mu \$dt >g\$gpu.log 2>&1 </dev/null & echo \$! >g\$gpu.pid;done"
