set -eu
for D in 260 280 290 270; do
 mkdir -p ../cpu$D
 cp *.cpp generate.sh receiver.sh launch.py widegrid.py single.py run.py mixed.py centroid.py mirror2.py gal2.py emit.py project.py ../cpu$D/
 (
 cd ../cpu$D
 sed -i '' "s/280/$D/g" emit.py project.py run.py mirror2.py
 bash generate.sh >generate.log 2>&1
 bash receiver.sh >receiver.log 2>&1
 ../../round408/clocks/.venv/bin/python - <<'PY'
import numpy as np
from pathlib import Path
for i in range(16):
    assert np.isfinite(np.load(f'template{i}_0.npz')['raw']).all()
for p in Path('.').glob('wave_*.npy'):
    if p.stat().st_size>180000000:p.unlink()
PY
 )
done
