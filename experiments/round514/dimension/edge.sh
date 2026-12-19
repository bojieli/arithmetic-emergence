set -eu
export OPENBLAS_NUM_THREADS=1
python3 alternative.py
for v in 1 2;do
g++ -O3 -march=native -ffast-math -DTYPE=$v edge.cpp -o edge$v
sed "s@./clock@./edge$v@;s/f'd{/f'edge${v}_d{/;s/^jobs=.*/jobs=[(d,k,6) for d in [2,3] for k in [1,2]]/" sweep.py > edge$v.py
python3 edge$v.py >edge$v.txt
done
