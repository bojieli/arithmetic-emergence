set -eu
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python3 matched.py prep >matched.log
sed "s@^jobs=.*@jobs=[(f,m,e,1,.05,450) for f in ('a','b') for m in ('native','equil') for e in [.0002,-.0002]]@" long.py >match.py
tar -cf - match.py size_?_*.bin |ssh cloudml3 'cd /public-tools/r594; tar -xf -'
mier-connect ssh cloudml3 -- 'cd /public-tools/r594; OPENBLAS_NUM_THREADS=1 python3 match.py'
ssh cloudml3 'cd /public-tools/r594; tar -czf - long_size_?_*.npz'|tar -xzf - -C width
