import sys
sys.path.insert(0,'../../round1232/three')
from core import *
radii=np.array([0,6,12,24,36,48,60,72,96,120,np.inf])
def read(m,a,n):
 p,j,s,q,g,b,o=prepare(m,0,a,n)
 R=radii[1:-1,None]
 weights=np.vstack([np.ones_like(p),2*j1(R*p)/(R*p)])*(j*s)
 weights/=weights.sum(axis=1,keepdims=True)
 # Single extra column for the plane projection
 b=np.r_[b,1.]
 o=np.column_stack([o,np.sqrt(m*m+(c*q)**2)])
 weights=np.pad(weights,((0,1),(0,1)))
 weights[-1,-1]=1
 def sample(T,d):
  y=[]
  for l in range(0,len(T),32):
   u=T[l:l+32,None,None];v=d[l:l+32,None,None]*(1-b)
   z=o*(u-v)
   signal=(np.cos(z)-1j*m/o*np.sin(z))*np.cos(c*q[:,None]*v)
   y.append((signal*g[:,None]).sum(axis=1)@weights.T)
  return np.vstack(y).T
 results={'ref':sample(tr,np.zeros_like(tr))}
 for r in [.8,1.25]:
  dt=path(r,0)
  results[r]=sample(t+dt,dt)
 return results
rows=[]
for n in [48,64]:
 for a in [1,0]:
  histories=[read(m,a,n) for m in masses]
  for r in [.8,1.25]:
   T=t+path(r,0)
   for k,R in enumerate(radii):
    errors=[];steps=[];amp=[]
    for h in histories:
     ref,y=h['ref'][k],h[r][k]
     steps.extend([np.diff(phase(ref)),np.diff(phase(y))]);amp.extend([abs(ref).min(),abs(y).min()])
     errors.append(PchipInterpolator(phase(ref),tr,extrapolate=False)(phase(y))-T)
    steps=np.concatenate(steps)
    assert np.isfinite(errors).all()
    scores=stat(r,0,0,errors)
    age=max(abs(np.array(errors)[:,960]))
    ok=scores['bad']==0 and age<=.05 and min(amp)>.05 and np.min(steps)>0 and np.max(steps)<np.pi
    rows.append(dict(nodes=n,a=a,r=r,R=R,age=age,amp=min(amp),lo=np.min(steps),hi=np.max(steps),passed=int(ok),**scores))
save('disk',rows)
for a in [1,0]:
 for R in radii:
  f=[x for x in rows if x['a']==a and x['R']==R]
  peak=lambda y:max(abs(x[k]) for x in y for k in ('light','heavy','gap'))
  print(a,R,round(peak(f[2:]),2),round(max(x['age'] for x in f),5),min(x['passed'] for x in f),abs(peak(f[:2])-peak(f[2:])))
