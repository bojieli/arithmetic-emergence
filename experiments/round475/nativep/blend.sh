set -eu
id=p13_0.9493895_0.2_160_first
python3 - <<'PY'
import numpy as np
s='p13_0.9493895_0.2_160_first_'
a=np.fromfile(s+'4..02.bin')
b=np.fromfile(s+'6.bin')
assert a.shape==b.shape and a[0]==b[0]
for t in [.5,.25,.125,-.5]:(b+t*(a-b)).tofile(str(t)+'.mix')
PY
for t in 0.5 0.25 0.125 -0.5;do
./wells .4 .02 3400 <$t.mix >blend$t.ext &
done
wait
