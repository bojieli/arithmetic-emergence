set -eu
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for file in fine_0.394591845_4.npz fine_0.394591845_1.npz balance.py radial.py launch.py sol1.0.npz; do
 test -e "$file" || ln -s /public-tools/r466/"$file" .
done
g++ -O3 -ffast-math -march=native capture.cpp -o capture
python3 run.py
