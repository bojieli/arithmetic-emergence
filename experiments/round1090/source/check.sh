set -eu
py=${PYTHON:-../../round408/clocks/.venv/bin/python3}
shasum -a 256 -c frozen.sha256
shasum -a 256 -c hydrogen.sha256
./source 2 .2 31000 30000 3 0 400 .25 ../../round1087/angular/pol.bin <../../round654/formation/gaussian_1e-05.bin >check.txt 2>/dev/null
"$py" - <<'PY'
import numpy as np
a,b,c=[np.loadtxt(f) for f in ('second.txt','../../round1087/angular/octupole.dat','check.txt')]
assert np.array_equal(c[:,:4],a[:len(c),:4]) and not np.array_equal(c[:,4:],a[:len(c),4:])
print('Same executable changing only polarization, background exact through',c[-1,0])
for p,q in [(c,b[:len(c)]),(a,b)]:
 d=abs(p[:,1:4]-q[:,1:4])
 quantum=10**(np.floor(np.log10(np.abs(q[:,1:4])))-11)
 print('Cross-build through',p[-1,0],'max abs',d.max(0),'max in 12-digit print units',np.max(d/quantum,axis=0))
PY
rm check.txt
