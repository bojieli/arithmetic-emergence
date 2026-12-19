set -eu
for h in cloudml cloudml2 cloudml3 cloudml4;do
 (scp -O reduce.py "$h":/public-tools/r642/;mier-connect ssh "$h" -- 'cd /public-tools/r642; OPENBLAS_NUM_THREADS=1 python3 reduce.py mixed_*.raw';scp -O "$h:/public-tools/r642/*_r641.npz" .)&
done
wait
