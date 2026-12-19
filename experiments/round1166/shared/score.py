import numpy as np,sys
from scipy.interpolate import PchipInterpolator
sys.path.insert(0,'../../round1108/path')
from scan import scan
T=np.arange(8001)
def data(r,a,path,k):
 d=[]
 for name,sg in [('rest',0),(a,1)]:
  with np.load(f'{r}-{name}.npz') as raw:p,q=raw['p'],raw['q']
  ref=np.load(f'../../round{r}/{path}/compact/{name}-modes.npz')['nominal']
  np.testing.assert_allclose(q[:,36],ref[:,k]+1j*ref[:,k+1],atol=1e-10)
  if r==1147:
   b=np.load(f'../../round1143/recenter/readings/half{name}.npz')
   np.testing.assert_allclose(p,b['causal'],atol=1e-9,rtol=0)
   np.testing.assert_allclose(sample(q,p-sg*T*.5),b['causalq'],atol=1e-10)
  d.append((p,q))
 return d
def sample(q,x):
 a=36+2*x;j=np.floor(a).astype(int)
 assert min(j)>=3 and max(j)<=68
 f=a-j
 return sum(q[T,j+k]*np.prod([(f-l)/(k-l) for l in range(-3,5) if k!=l],axis=0) for k in range(-3,5))
D={'L':data(1141,'axial','space',0),'W':data(1147,'wide','wide',5),'S':data(1142,'scaled','spatial',5)}
def measure(paths,label,n=7987):
 print('path',label,flush=True)
 R=[]
 for i,p in enumerate(paths):
  s=np.diff(p[:n])
  assert max(abs(s))<1
  if n<8001:assert max(abs(p[14:]-p[:-14]))+2<14
  R.append(np.r_[0,np.cumsum(np.sqrt(1-s*s))])
 S,U=R
 Y={}
 for name,d in D.items():
  P=[]
  for i,(p,(_,q)) in enumerate(zip(paths,d)):
   z=sample(q,p-i*.5*T)[:n]
   phi=-np.unwrap(np.angle(z));phi-=phi[0]
   a=min(abs(z[2000:]))/abs(z[0])
   assert a>.05 and min(np.diff(phi))>0 and max(np.diff(phi))<np.pi
   P.append(phi)
  Y[name]=PchipInterpolator(P[0],S,extrapolate=False)(P[1])
  assert np.isfinite(Y[name]).all()
 for name,r in list(Y.items())+[(x+'-L',Y[x]-Y['L']+U) for x in ['W','S']]:
  c=scan(r,U,1000);f=scan(r,U,3000)
  print(name,'whole',round(1e6*((r[-1]-r[2000])/(U[-1]-U[2000])-1),4),'peak',round(c['worst'],5),c['i'],c['j'],c['bad'],c['n'],'long',round(f['worst'],5))
 return Y,U
if __name__=='__main__':
 measure([T*0,T*.5],'nominal',8001)
 for name,d in D.items():measure([p for p,q in d],name)
