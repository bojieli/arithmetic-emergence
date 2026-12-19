set -eu
cd "$(dirname "$0")"
src=$(cat ../../round384/match/host)/s1
d=$(ssh cloudml2 'mktemp -d /public-tools/symmetric385.XXXXXXXX')
echo "$d">host
ssh cloudml2 "cat >$d/run" <run
ssh cloudml2 "cd $d && cp $src/restore.cu $src/profile20.bin $src/t1_12_250_0_0.* $src/t1_12_250_31_0.* . && export CUDA_VISIBLE_DEVICES=6 && test \$(nvidia-smi -i 6 --query-gpu=memory.used --format=csv,noheader,nounits) -lt 60000 && { nohup bash -e >log 2>&1 <run & }" 
