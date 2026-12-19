set -eu
scp -O ../../round623/native/mixed_0.bin cloudml:/public-tools/r642/
mier-connect ssh cloudml -- 'cd /public-tools/r642 && test "$(nvidia-smi -i 1 --query-gpu=memory.used --format=csv,noheader,nounits)" -lt 50 && (export CUDA_VISIBLE_DEVICES=1; nohup ./radial 1 .05 1200000 mixed_0_1_.05.raw <mixed_0.bin >mixed_0_1_.05.txt 2>gpu1.log & echo $! >>pids)'
sh send.sh cloudml4 0 1 .1 0
