set -eu
send(){
 host=$1;shift
 tar cf - generate.py media.npz observer.cu protocol.md|mier-connect ssh "$host" -- "set -eu; mkdir -p /dev/shm/r1094/raw; cd /dev/shm/r1094;tar xf -; export TMPDIR=\$PWD; /usr/local/cuda/bin/nvcc -O3 -arch=native observer.cu -o observer; set -- $*; while [ \$# -gt 0 ];do gpu=\$1;lane=\$2;shift 2;test ! -e lane\$lane.log;test \"\$(nvidia-smi -i \$gpu --query-gpu=memory.free --format=csv,noheader,nounits)\" -gt 16384;nohup env CUDA_VISIBLE_DEVICES=\$gpu OPENBLAS_NUM_THREADS=1 python3 generate.py \$lane </dev/null >lane\$lane.log 2>&1 & echo \$!; done"
}
send cloudml2 0 0
send cloudml3 0 1 2 2 3 3
