set -eu
scp -O run.cu cloudml2:/public-tools/r657/wide.cu
mier-connect ssh cloudml2 -- 'cd /public-tools/r657;set -e;export TMPDIR=$PWD CUDA_VISIBLE_DEVICES=5; /usr/local/cuda/bin/nvcc -O3 -arch=native wide.cu -o wide;test "$(readlink /proc/914367/exe)" = "$PWD/radial";kill 914367;while test -e /proc/914367/exe;do sleep 1;done;mv weak_1e-05_.025.txt interrupted.log;nohup ./wide 1 .025 100000000 <weak_1e-05.bin >weak_1e-05_.025.txt 2>gpu5b.log & echo 5 $! >>pids'
