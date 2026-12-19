set -eu
export CUDA_VISIBLE_DEVICES=3 OPENBLAS_NUM_THREADS=1
/usr/local/cuda/bin/nvcc -O3 -arch=native sim.cu -o sim
python3 prepare.py
python3 panel.py >panel.log
python3 read.py free shell{1..4} >results.txt
cat results.txt
