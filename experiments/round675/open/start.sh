set -eu
h=$1;g=$2;name=$3;shift 3
echo "$h $g $name $*" >>plan.log
mier-connect ssh "$h" -- "cd /public-tools/r675 && test ! -e $name.txt && test \$(nvidia-smi -i $g --query-gpu=memory.used --format=csv,noheader,nounits) -lt 50 && (export CUDA_VISIBLE_DEVICES=$g;nohup ./cube $* </dev/null >$name.txt 2>$name.log & echo \$! >>pids)"
