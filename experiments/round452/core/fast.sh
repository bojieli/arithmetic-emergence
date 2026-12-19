set -eu
export CUDA_VISIBLE_DEVICES=0 PYTHONPATH=/public-tools/r410/py R410PY=/public-tools/r410/py
test ! -e runs/fast44.args.json
python3 core.py --out runs/fast44 --dx 2 --T 1200 --pin 1 --N 256 --rule orig --ic ball:sol1.2.npz --light 0.4 >runs/fast44.out 2>&1
