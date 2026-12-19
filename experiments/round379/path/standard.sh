set -eu
cd "$(dirname "$0")"
r=$1
d=$(cat path$r)
src=$(cat ../relax/host$r)
ssh cloudml "cd $d && cp $src/t${r}_10_250_31_3.* $src/t${r}_10_250_0_0.* . && export CUDA_VISIBLE_DEVICES=$((r+1)) && { nohup python3 standard.py $r >stdlog 2>&1 </dev/null & }"
