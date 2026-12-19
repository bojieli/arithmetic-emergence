set -eu
host=$1;g=$2;file=$3;T=$4
echo "$*" >>plan.log
mier-connect ssh "$host" -- "cd /public-tools/r684 && test ! -e $file.txt && (export CUDA_VISIBLE_DEVICES=$g; nohup sh -c 'while :;do u=\$(nvidia-smi -i $g --query-gpu=memory.used --format=csv,noheader,nounits) && [ \"\$u\" -lt 50 ] && break;sleep 5;done;exec ./radial 1 .05 $T' <$file.bin >$file.txt 2>$file.log & echo \$! >>pids)"
