set -eu
export OPENBLAS_NUM_THREADS=1
sed 's/seed==3?sin(2\*p\*z):cos(2\*p\*z)/seed==3?sin(2*p*z):seed==4?1.:cos(2*p*z)/' test.cpp >neutral.cpp
grep -q 'seed==4' neutral.cpp
g++ -O3 -march=native -ffast-math neutral.cpp -o neutral
sed "s@'./test'@'./neutral'@" run.py >neutral_run.py
sed 's/from run import/from neutral_run import/' neutral.py >go.py
python3 go.py >neutral.log
