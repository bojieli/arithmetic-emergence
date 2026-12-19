set -eu
mkdir -p width
cd width
cp ../width.py .
for f in mixed pure; do
 ln -sf ../../../round494/moving/$f.npz .
 ln -sf ../$f.npz alt$f.npz
done
python3 width.py prep
tar -cf - width.py size_*.bin |ssh cloudml3 'cd /public-tools/r594; tar -xf -'
mier-connect ssh cloudml3 -- 'cd /public-tools/r594; OPENBLAS_NUM_THREADS=1 python3 width.py'
ssh cloudml3 'cd /public-tools/r594; tar -czf - size_*450.npz'|tar -xzf -
