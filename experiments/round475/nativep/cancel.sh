set -eu
id=p13_0.9493895_0.2_160_first
python3 - <<'PY'
import numpy as np
s='p13_0.9493895_0.2_160_first_'
a=np.fromfile(s+'4..02.bin')
b=np.fromfile(s+'6.bin')
assert a.shape==b.shape and a[0]==b[0]
for t in [-.05,-.02,-.032644692545315]:(b+t*(a-b)).tofile(str(t)+'.mix')
PY
for t in -0.05 -0.02 -0.032644692545315;do
./wells .4 .02 3400 <$t.mix >blend$t.ext &
done
wait
