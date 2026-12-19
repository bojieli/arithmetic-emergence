import sys
sys.path.insert(0,'../../round996/neutral')
from forecast import *
from trajectory import path
from returncheck import monitor
from balance import check
files=[Path("998"+tag+".dat")for tag in ['plus','minus']]
a,b=[np.fromfile(f).reshape(961,13,125)for f in files]
for name,y in [('plus',a),('minus',b),('odd',.5*(a-b)),('even',.5*(a+b))]:
    print(name)
    monitor(y)
for cubic in [True,False]:metrics(998,[a,b],cubic)
for d in [2,4,8]:
    X,Y=[path(z.mean(2),d) for z in [a,b]]
    print('point ODE',d,.5*(X-Y),.5*(X+Y))
check(998)
