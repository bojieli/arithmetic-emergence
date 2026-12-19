set -eu
for r in "$@";do
 for h in cloudml cloudml2 cloudml3 cloudml4;do
 if [ "$r" = r644 ] && [ "$h" = cloudml2 ];then continue;fi
 (scp -O refine.py reduce.py "$h":/public-tools/$r/;mier-connect ssh "$h" -- "cd /public-tools/$r; OPENBLAS_NUM_THREADS=1 python3 refine.py mixed_*.raw";scp -O "$h:/public-tools/$r/*_r641_$r.npz" .)&
 done
 wait
done
