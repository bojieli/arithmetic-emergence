set -eu
export OPENBLAS_NUM_THREADS=1
sed 's/alpha=.5\*(d-1)/alpha=2\/(q-2)/' clock.cpp >fixed.cpp
g++ -O3 -march=native -ffast-math fixed.cpp -o fixed
sed "s@./clock@./fixed@;s/f'd{/f'fixed_d{/;s/^jobs=.*/jobs=[(d,k,q) for d in [2,3,4,5] for k in [1,2] for q in [4,6]]/;s@ratio/((d-1)/2),ratio/((d-1)\*(q-2)/4)@ratio*(q-2)/2,ratio@" sweep.py >fixed.py
python3 fixed.py >fixed.txt
