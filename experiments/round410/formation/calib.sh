#!/bin/bash
# omega_c estimator calibration: put each saved branch solution in the production box+detector.
cd /tmp/r410; mkdir -p cal
export PYTHONPATH=/tmp/r410/py R410PY=/tmp/r410/py CUDA_VISIBLE_DEVICES=7
for f in sol1.0 sol1.2 solw0.80 solw0.70 solw0.60 solw0.50 solw0.40; do
  [ -f $f.npz ] || continue
  python3 form.py --ic ball:$f.npz --N 256 --dx 2 --pin 1 --T 200 --rho0 1e-4 --light 50 --full 50 --proj 1000 --out cal/$f > cal/$f.log 2>&1
  echo "== $f  $(python3 -c "
import numpy as np,json
d=np.load('$f.npz'); print('true w/m %.5f N %.3f E %.3f'%(float(d['w'])/0.4156269377774533,float(d['N']),float(d['E'])),end='  ')
L=[json.loads(l) for l in open('cal/$f.full.jsonl')]
import statistics
ws=[l[8]/0.4156269377774533/r['Y0'] for r in L for l in r['lumps']]
Js=[l[6] for r in L for l in r['lumps']]
print('meas w/(m Y0) %.5f  J40 %.2f  nl %d  E_box %.3f N2_box %.3f'%(statistics.mean(ws) if ws else float('nan'), statistics.mean(Js) if Js else 0, L[-1]['nl'], L[-1]['E'], L[-1]['N2']))
")"
done
