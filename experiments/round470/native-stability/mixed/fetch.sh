set -eu
ssh cloudml3 'cd /public-tools/r470/mixed; OPENBLAS_NUM_THREADS=1 python3 assess.py >assess.log; tar cf - local assess.log odd.cpp'|tar xf -
grep -E "odd|growth|nonlinear" assess.log
