set -eu
mier-connect ssh cloudml2 'set -eu
cd /public-tools/r595
test -s weak_kick_0.0_1000_1.5_0.05_70.npz
grep "done" gpu1.log
if kill -0 891372 2>/dev/null; then exit 2; fi
python3 -c "import numpy as np;f=np.load(\"weak_kick_0.0_1000_1.5_0.05_70.npz\");assert len(f.files)==6 and all(len(f[k])==1001 and np.isfinite(f[k]).all() for k in f.files)"
cd /public-tools/r596
test ! -f log
sh launch.sh 1'
