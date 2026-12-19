from runs import *
from scipy.interpolate import PchipInterpolator
import csv
B=.95;c=np.sqrt(B);t=np.arange(1473)/4
def mass(k):return np.sqrt((1-np.cos(2*np.pi*k/5))/4)
def save(filename,rows):
 with open(filename+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def field(q,k):return q[:,12+2*(k-1)]+1j*q[:,13+2*(k-1)]
def phase(u):return -np.unwrap(np.angle(u/u[0]))
def observed(j,d,W,kind):
 return [np.load(path(j,d,W,k))['q'] for k in [0,kind]]
def measure(r,q,end,p=None,cut=32):
 x=q[:,1];w=np.arange(512,4*end+1)
 v=4*np.diff(x)/c
 tau=np.r_[0,np.cumsum(.25*np.sqrt(1-v*v))]
 i,l=np.where(tau[w][None,:]-tau[w][:,None]>=cut);i=w[i];l=w[l]
 alpha=[];amp=[];steps=[]
 for k in [1,2]:
  U,V=[field(z,k) for z in [r,q]]
  P,Q=(phase(U),phase(V)) if p is None else p[k-1]
  z=PchipInterpolator(P,t,extrapolate=False)(Q)
  assert np.isfinite(z[w]).all(),(k,P[0],P[-1],Q[512],Q[w[-1]])
  alpha.append(z)
  amp.extend([min(abs(u[:w[-1]+1]/u[0])) for u in (U,V)])
  steps.extend([np.diff(p[:w[-1]+1]) for p in [P,Q]])
 def rate(z):return 1e6*(z[l]-z[i])/(tau[l]-tau[i])
 def peak(z):return z[np.argmax(abs(z))]
 a,b=alpha
 e,f=rate(a-tau),rate(b-tau);g=f-e
 bad=(abs(e)>500)|(abs(f)>500)|(abs(g)>500)
 s=lambda y:y[w[-1]]-y[w[0]]
 V=np.polyfit(t[w],x[w],1)[0]/c
 ret=min(q[w,10])
 passed=int(V>.14 and max(abs(v))<1 and min(amp)>.05 and np.min(steps)>0 and np.max(steps)<np.pi and ret>.5 and not bad.any())
 return dict(speed=V,first=peak(e),second=peak(f),gap=peak(g),bad=sum(bad),n=len(i),ret=ret,ret2W=min(q[w,11]),amp=min(amp),lo=np.min(steps),hi=np.max(steps),vmax=max(abs(v)),age=s(tau),a1=s(a),a2=s(b),passed=passed)
if __name__=='__main__':
 rows=[]
 for j,d,W,k in tasks():
  if not k:continue
  r,q=observed(j,d,W,k)
  drift=max(abs(q[:,2]-q[:,2][0]-q[:,3]))/q[0,2]
  straight=max(abs(q[512:,1]-q[512,1]-(t[512:]-128)*q[512,4]))
  for end in [208,360]:
   m=measure(r,q,end)
   rows.append(dict(h=2.**-j,d=d,W=W,kind=k,end=end,**m,work=drift,straight=straight))
 save('scores',rows)
