set -eu
mier-connect ssh cloudml2 -- 'cd /public-tools/r684 && test ! -e pilot.txt && (export CUDA_VISIBLE_DEVICES=3; nohup sh -c '\''while :;do u=$(nvidia-smi -i 3 --query-gpu=memory.used --format=csv,noheader,nounits) && [ "$u" -lt 50 ] && break;sleep 4;done;exec ./radial 1 .05 40000'\'' <gaussian_1e-05.bin >pilot.txt 2>pilot.log & echo $! >pid)'
