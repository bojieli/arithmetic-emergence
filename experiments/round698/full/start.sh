set -eu
mier-connect ssh cloudml4 -- 'cd /public-tools/r698 && test ! -e generic.txt && (export CUDA_VISIBLE_DEVICES=6;nohup sh -c '\''while :;do u=$(nvidia-smi -i 6 --query-gpu=memory.used --format=csv,noheader,nounits) && [ "$u" -lt 50 ] && break;sleep 4;done;exec ./cube 80 4 .125 40000 1.15 220 .06 1 1 .05'\'' </dev/null >generic.txt 2>generic.log & echo $! >generic.pid)'
