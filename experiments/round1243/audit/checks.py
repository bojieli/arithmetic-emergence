from run import *
import re
g=Path('../../round1242/binding/graph.h').read_text()
def read(s):return np.array([float(t) for t in re.search(r' '+s+r'\[25\]=\{(.+?)\}',g)[1].split(',')])
x,z=np.divmod(np.arange(25),5)
D=np.vstack([np.eye(25)[((x+1)%5)*5+z]-np.eye(25),np.eye(25)[5*x+(z+x)%5]-np.eye(25)])/np.sqrt(8)
M=D.T@D
Z=np.array([read('r0'),read('i0'),read('r1'),read('i1')])
assert np.max(abs(Z@Z.T/25-.5*np.eye(4)))<1e-14
assert np.max(abs(Z@M-np.repeat([m0*m0,m1*m1],2)[:,None]*Z))<1e-14
assert np.max(abs(Z.sum(1)))<1e-13
np.random.seed(441)
n=50;h=.5;rtest=h*np.arange(1,n+1)
u=np.random.normal(size=(n,25))
dir=np.random.normal(size=u.shape);dir[-1]=0
def energy(u):
 x=u/rtest[:,None]+1
 a=(rtest[:,None]*x**2)@D.T
 return .5*.95*np.sum((np.diff(x,axis=0)/h)**2*(rtest[1:]*rtest[:-1])[:,None])+np.sum(a*a)/8
q=u/rtest[:,None]+1
force=.95*np.diff(np.vstack((np.zeros(25),u)),n=2,axis=0)/h**2-(rtest[:,None]*q*(q*q@M)/2)[:-1]
exact=np.sum(dir[:-1]*force)
pert=1e-12
diff=energy(u+1j*dir*pert).imag/pert
print('force relative error',abs(1+diff/exact));assert abs(1+diff/exact)<1e-12
for k in ['ground','gauss','linear','freegauss']:
 p=profile(.5,768,86,k)
 y=old((.5,768,86,k,0,0))
 assert abs(y[0,5]-p[0,0]/2)<1e-12 and abs(y[0,7]-p[0,1]/2)<1e-12 and abs(y[0,9]-p[0,2])<1e-12
 tail=.95*p[-1,2]**2*len(p)*.5/2
 print(k,'tail',tail,'E',y[0,1],'corrected min',min(y[:,4])/(y[0,1]+tail))
for d in (24,96):
 for b in (.02,-.02):
  key=(.5,520,86,'ground',d,b)
  q=old(key)
  p=old((.5,640,86,'ground',0,0))
  w=(q[:,0]>=280)&(q[:,0]<=460)
  print('shell',d,b,'intervals',intervals(q,p,d,b),'prior leakage',np.max(abs(q[:194,5:]-p[:194,5:])), 'mean residual in plateau vs free plus rest',np.max(abs(q[w,9]-b-p[:len(q),9][w])),'domain drift',max(abs(q[:,1]/q[0,1]-1)),'all',min(q[:,4]/q[0,1]))
