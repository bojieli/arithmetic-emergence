set -eu
cd "$(dirname "$0")"
ssh cloudml2 "OPENBLAS_NUM_THREADS=1 python3 - $(cat host?|tr '\n' ' ')" <../../round395/local/score.py >results.txt
cat results.txt
for r in 1 2;do
 ssh cloudml2 "cd $(cat host$r);python3 - $(cat ../../round393/refine/host$r) $r" <<'PY'
import sys,numpy as np
a=np.loadtxt(f'n700_s{sys.argv[2]}_a12_dt250_v0_0.dat')
b=np.loadtxt(f'{sys.argv[1]}/h700_s{sys.argv[2]}_a12_dt250_v0_0.dat')
print('all times global replay',a.shape,abs(a[:,:82]-b).max())
np.testing.assert_allclose(a[:,:82],b,rtol=1e-8,atol=1e-9)
PY
done
