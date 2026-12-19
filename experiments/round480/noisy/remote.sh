set -eu
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
g++ -O3 -march=native -fPIC -shared response.cpp -o response.so
python3 -u observe.py >generate.txt
for program in verify fit nonlinear correct positive strong contrast; do
    python3 -u "$program.py" >"$program.txt"
done
