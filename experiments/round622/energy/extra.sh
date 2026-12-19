set -eu
host=cloudml5
scp -O mixed_swap_1e-05.bin "$host:/public-tools/r622/"
mier-connect ssh "$host" -- 'cd /public-tools/r622 && test "$(nvidia-smi -i 0 --query-gpu=memory.used --format=csv,noheader,nounits)" -lt 50 && (export CUDA_VISIBLE_DEVICES=0; nohup ./radial 1 .05 1500000 <mixed_swap_1e-05.bin >mixed_swap_1e-05_.05.txt 2>gpu0.log & echo $! >>pids)'
