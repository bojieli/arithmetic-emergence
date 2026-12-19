import numpy as np
from pathlib import Path
from catalog import cases,jobs
from holdout import execute
import io,contextlib
import test
cases['repeat']=(.5,.5,['1141-rest','1147-rest'],['1141-axial','1147-wide'])
out=io.StringIO()
with contextlib.redirect_stdout(out):execute('repeat')
def peaks(s):
 return np.array([float(l.split()[4]) for l in s.splitlines() if l.startswith(('L ','W ','W-L '))])
r=peaks(out.getvalue())
np.testing.assert_allclose(r[:3],peaks(Path('blind.log').read_text())[:3],rtol=0,atol=.00002)
np.testing.assert_allclose(r[3:6],peaks(Path('test.log').read_text())[:3],rtol=0,atol=.00002)
np.testing.assert_allclose(r[6:],peaks((test.base/'mean.log').read_text())[:3],rtol=0,atol=.00002)
assert max(abs(peaks(Path('test.log').read_text())))<500
assert max(abs(peaks(Path('blind.log').read_text())))<500
for log,n in [('blind.log',36),('test.log',24)]:assert len(peaks(Path(log).read_text()))==n
print('large step reconstruction',r)
