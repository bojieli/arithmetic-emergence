import sys
sys.path[:0]=['../../round1232/three','../../round1235/radial']
from core import *
import adapted,spectra
W=np.loadtxt('weights.csv',delimiter=',')
def histories(i,source,n):
 m=masses[i];k,w=leg(n,0,.2);mu,v=leg(n,0,1)
 o=np.sqrt(m*m+c*c*k*k)
 p=k[:,None]*np.sqrt(1-mu**2)
 q=k[:,None]*mu
 beta=c*c*p*p/(m*m+c*c*p*p)
 g=w*k*source.spectrum(i,k)/o
 B=j0(np.arange(25)[:,None,None]*p)*v
 def sample(T,d):
  out=[]
  for l in range(0,len(T),64):
   u=T[l:l+64,None]-128
   delay=d[l:l+64,None,None]*beta
   base=g*np.exp(-1j*u*o)
   field=base[:,:,None]*np.exp(1j*o[:,None]*delay)*np.cos(c*q*delay)
   out.append(field.reshape(len(u),-1)@B.reshape(25,-1).T)
  H=np.vstack(out).T
  return (W@H)/H[0,0]
 results={'ref':sample(tr,np.zeros_like(tr))}
 for r in [.8,1.25]:
  dt=path(r,0)
  results[r]=sample(t+dt,dt)
 return results
rows=[]
for n in [40,64]:
 for source in [spectra,adapted]:
  hs=[histories(i,source,n) for i in range(2)]
  for k,weight in enumerate(W):
   for r in [.8,1.25]:
    T=t+path(r,0)
    errors=[];steps=[];amp=[];noise=[]
    for h in hs:
     ref,y=h['ref'][k],h[r][k]
     steps.extend([np.diff(phase(ref)),np.diff(phase(y))])
     strength=min(abs(ref).min(),abs(y).min())
     amp.append(strength/abs(ref[0]));noise.append(abs(weight).sum()/strength)
     if np.all(np.diff(phase(ref))>0):
      errors.append(PchipInterpolator(phase(ref),tr,extrapolate=False)(phase(y))-T)
    steps=np.concatenate(steps)
    ok=min(amp)>.05 and min(steps)>0 and max(steps)<np.pi and len(errors)==2 and np.isfinite(errors).all()
    peak=age=np.nan
    if ok:
     scores=stat(r,0,0,errors)
     peak=max(abs(scores[x]) for x in ('light','heavy','gap'))
     age=max(abs(np.array(errors)[:,960]))
    rows.append(dict(nodes=n,source=source.__name__,id=k,r=r,L=abs(weight).sum(),noise=max(noise),amp=min(amp),peak=peak,age=age,signal=int(ok),passed=int(ok and peak<=500 and age<=.05)))
save('scores',rows)
for n in [40,64]:
 for name in ['spectra','adapted']:
  valid=[]
  for k in range(len(W)):
   a,b=[x for x in rows if x['id']==k and x['source']==name and x['nodes']==n]
   if a['signal'] and b['signal']:valid.append((max(a['peak'],b['peak']),k,max(a['noise'],b['noise']),max(a['age'],b['age'])))
  print(n,name,len(valid),sorted(valid)[:3])
