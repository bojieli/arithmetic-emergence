set -eu
for f in protocol acq axis blind raw;do shasum -a 256 -c "$f.sha256";done
python3 score.py
python3 blind.py
if [ "${FULL:-0}" = 1 ];then
 export OPENBLAS_NUM_THREADS=1
 work=$(mktemp -d)
 trap 'rm -f "$work/"*.json "$work/"*.bin "$work/"*.py "$work/"*.cpp "$work/"*.sh "$work/"*.dat;rmdir "$work"' EXIT
 cp *.py parent.cpp run.sh *.json independent.dat "$work"
 (cd "$work";export PYTHONDONTWRITEBYTECODE=1;python3 build.py;sh run.sh;python3 patch.py;python3 record.py;python3 score.py;python3 blind.py)
 python3 - "$work" <<'PY'
import numpy as np,sys
for k in ('sectors.bin','micro.bin'):
 assert np.max(abs(np.fromfile(k,dtype='<f8')-np.fromfile(sys.argv[1]+'/'+k,dtype='<f8')))<1.e-8
PY
fi
