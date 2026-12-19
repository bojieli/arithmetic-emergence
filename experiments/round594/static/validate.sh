set -eu
sed 's@round(1\./dt)@round(3./dt)@' test.cpp >verify.cpp
tar -cf - validate.py verify.cpp |ssh cloudml3 'cd /public-tools/r594; tar -xf -'
mier-connect ssh cloudml3 -- 'cd /public-tools/r594; g++ -O3 -march=native -ffast-math verify.cpp -o verify; OPENBLAS_NUM_THREADS=1 python3 validate.py'
ssh cloudml3 'cd /public-tools/r594; tar -czf - verify_size*.npz'|tar -xzf - -C width
