set -eu
cd /public-tools/r579
while [ -d /proc/884076 ] || [ -d /proc/883950 ];do sleep 15;done
test ! -e stop
python3 - <<'PY'
import numpy as np
f=np.load('/public-tools/r578/mixed_rest_0.0_2100_1.5_0.05_70.npz')
for k in ['peak','centroid','amp','phase','ac','pc']:
 assert f[k].shape==(2101,) and np.isfinite(f[k]).all()
print('prior archive checked')
PY
[ "$(nvidia-smi -i 1 --query-gpu=memory.used --format=csv,noheader,nounits)" -lt 20 ]
test ! -e stop
sh launch.sh 1
