#!/bin/bash
cd /tmp/r410; mkdir -p cal
export PYTHONPATH=/tmp/r410/py R410PY=/tmp/r410/py CUDA_VISIBLE_DEVICES=7
for f in sol1.0 solw0.80 solw0.70 solw0.60 solw0.50 solw0.40; do
  python3 calib3.py $f 2>&1 | grep -v '^relax'
done
echo CALIB3DONE
