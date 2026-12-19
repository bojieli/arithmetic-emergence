set -eu
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
g++ -O3 -fPIC -shared kernel.cpp -o kernel.so
python3 -u run.py >results.txt
g++ -O3 -fPIC -shared extend.cpp -o extend.so
python3 -u extended.py >extended.txt
python3 -u quad.py >quad.txt
python3 summary.py >summary.txt
