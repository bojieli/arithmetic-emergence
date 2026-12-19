set -eu
cd width
cp ../long.py .
python3 long.py prep
tar -cf - long.py size_*0002.bin |ssh cloudml3 'cd /public-tools/r594; tar -xf -'
mier-connect ssh cloudml3 -- 'cd /public-tools/r594; OPENBLAS_NUM_THREADS=1 python3 long.py'
ssh cloudml3 'cd /public-tools/r594; tar -czf - long_size*.npz'|tar -xzf -
