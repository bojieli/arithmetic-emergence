from paired import *
from explore665 import prev,p
d=np.array([endpoints(prev/(r['case']+'_1e-05_.05.txt')) for r in p])
assert abs(d[0,0]-.883884769)<1.e-8
assert abs(d[-1,0]-.756219726)<1.e-8
summary('Rehearsal on R665 archive using first 12 rows in forecast order',d[:12].reshape(6,2,-1))
