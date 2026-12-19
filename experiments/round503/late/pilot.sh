set -eu
export CUDA_VISIBLE_DEVICES=6 PYTHONPATH=/public-tools/r410/py OPENBLAS_NUM_THREADS=1
test "$(nvidia-smi -i 6 --query-gpu=memory.used --format=csv,noheader,nounits)" -lt 50
/usr/local/cuda/bin/nvcc -O3 -arch=native evolve.cu -o evolve
sed -i '/^for cfg/cfor cfg in [(100,1,.05,76),(600,1,.025,50)]:run(*cfg)' pilot.py
for m in rest kick slow boost;do python3 -u pilot.py mixed $m;done
python3 score.py
