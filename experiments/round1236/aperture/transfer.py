import sys
sys.path.insert(0,'../../round1232/three')
from core import *
radii=np.array([0,6,12,24,36,48,60,72,96,120,144,192,240,np.inf])
sys.path.insert(0,'../../round1235/radial')
from spectra import spectrum
def read(m,a,n):
 k,w=leg(n,0,.2);mu,v=leg(n,0,1)
 o=np.sqrt(m*m+c*c*k*k)
 p=k[:,None]*np.sqrt(1-mu**2)
 q=k[:,None]*mu
 beta=c*c*p*p/(m*m+c*c*p*p)
 g=w*k*spectrum(masses.index(m),k)/o
 R=radii[1:-1,None,None]
 z=R*p
 D=j0(z) if a else 2*j1(z)/z
 weights=np.concatenate([np.ones_like(p)[None],D])*v
 plane=g/k**2
 def sample(T,d):
  out=[]
  for l in range(0,len(T),64):
   u=T[l:l+64,None]-128
   delay=d[l:l+64,None,None]*beta
   base=g*np.exp(-1j*u*o)
   field=base[:,:,None]*np.exp(1j*o[:,None]*delay)*np.cos(c*q*delay)
   out.append(np.column_stack([field.reshape(len(u),-1)@weights.reshape(len(weights),-1).T,np.exp(-1j*u*o)@plane]))
  H=np.vstack(out).T
  return H/H[:,0:1]
 results={'ref':sample(tr,np.zeros_like(tr))}
 for r in [.8,1.25]:
  dt=path(r,0)
  results[r]=sample(t+dt,dt)
 return results
rows=[]
for n in [40,64]:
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
save('transfer',rows)
for a in [1,0]:
 for R in radii:
  f=[x for x in rows if x['a']==a and x['R']==R]
  peak=lambda y:max(abs(x[k]) for x in y for k in ('light','heavy','gap'))
  print(a,R,round(peak(f[2:]),2),round(max(x['age'] for x in f),5),min(x['passed'] for x in f),abs(peak(f[:2])-peak(f[2:])))
