exec(open('score.py').read().split('for d,p in')[0])
from scipy.optimize import minimize_scalar
u=np.arange(-160,161)
a=[]
for d in [240,300]:
 y=age('m',d,1)-age('l',d,1)
 tau=2*d/c
 for j in [0,1]:
  print(d,j,'roundtrip',tau,'crossing 1 10 100',*[next(iter(np.flatnonzero(abs(y[j])>k)),np.nan)-tau for k in [1,10,100]])
 a.append(CubicSpline(np.arange(1021),y[0]))
def check(start,end):
 t=np.arange(start,end+1)
 def fit(dt):
  x=a[0](t+480/c);y=a[1](t+600/c+dt)
  scale=x@y/(x@x)
  return np.linalg.norm(y-scale*x)/np.linalg.norm(y),scale
 dt=minimize_scalar(lambda s:fit(s)[0],bounds=(-40,17),method='bounded').x
 print(start,end,'expected shift',120/c,'zero relerr and ratio',fit(0),'best shift residual',dt,'best',fit(dt))
for lo in [-160,0,40]:check(lo,160)
