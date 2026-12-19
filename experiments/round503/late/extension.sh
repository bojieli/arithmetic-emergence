set -eu
cd /public-tools/r503
export CUDA_VISIBLE_DEVICES=6 PYTHONPATH=/public-tools/r410/py OPENBLAS_NUM_THREADS=1
test "$(nvidia-smi -i 6 --query-gpu=memory.used --format=csv,noheader,nounits)" -lt 50
sed '/^for cfg/cfor cfg in [(1500,1.5,.05,70)]:run(*cfg)' pilot.py >extension.py
for m in rest kick slow boost;do python3 -u extension.py mixed $m;done
python3 score.py
