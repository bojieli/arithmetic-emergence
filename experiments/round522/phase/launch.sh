set -eu
cd /public-tools/r522
export CUDA_VISIBLE_DEVICES=6 OPENBLAS_NUM_THREADS=1
test "$(nvidia-smi -i 6 --query-gpu=memory.used --format=csv,noheader,nounits)" -lt 30
for f in ../r510/{native*.npz,*_rest_*.npz,*_pair_*.npz,*_rad_*.npz,evolve,run.py,score.py,rate.py};do ln -sf "$f" .;done
nohup python3 -u rotate.py 6 >log 2>&1 </dev/null & echo $!
