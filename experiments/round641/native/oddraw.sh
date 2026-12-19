set -eu
pids=''
for h in cloudml cloudml3 cloudml4;do
 (case "$h" in
 cloudml) f=weak_1e-05_1_.05;;
 cloudml3) f=weak_0_1_.05;;
 cloudml4) f=weak_1e-05_1_.025;;
 esac
 if [ -e "${f}_odd.npz" ] && python -c "import numpy as np; assert len(np.load('${f}_odd.npz')['measure'])==50" 2>/dev/null; then exit; fi
 scp -O weakraw.py oddraw.py odd360_weak_1_0.0*_1_0.0116.npz odd360_weak_1_0.0*_1_0.01208.npz "$h:/public-tools/r655/"
 mier-connect ssh "$h" -- "cd /public-tools/r655; OPENBLAS_NUM_THREADS=1 python3 oddraw.py $f.raw"
 scp -O "$h:/public-tools/r655/${f}_odd.npz" .)&
 pids="$pids $!"
done
for pid in $pids;do wait "$pid";done
