from run import *
from refine import file
from scipy.interpolate import PchipInterpolator
import csv
def phase(r,k,w):
 z=(r[k+'r']-1j*r[k+'i']+1j*(r['d'+k+'r']-1j*r['d'+k+'i'])/w)/2
 d=np.angle(z[:-1]*z[1:].conj())
 assert d.min()>0 and d.max()<np.pi and min(abs(z/z[0]))>.05
 assert min(r['inner']/np.maximum(r['non'],r['non'][0]))>=.5
 return np.r_[0,np.cumsum(d)]
for h in [.5,.25]:
 for b in [-1,1]:
  errors=[]
  for u in [.8,1,1.2]:
   read=locate if h==.5 else file
   r=np.load(read(u,h,4,b))['q']
   ref=np.load(read(u,h,0,0))['q']
   t=r['t'];T=t+b*delay(t,4)
   for k,w in zip('ab',[.4156269377774534,.3594356706798569]):
    errors.append(PchipInterpolator(phase(ref,k,w),ref['t'],extrapolate=False)(phase(r,k,w))-T)
  e=np.array(errors)
  n=0;p=q=0
  for j in range(1,len(T)):
   i=np.searchsorted(T,T[j]-32+1e-10,'right')
   if not i:continue
   n+=i
   v=(e[:,j,None]-e[:,:i])*(1e6/(T[j]-T[:i]))
   p=max(p,np.max(abs(v)));q=max(q,np.ptp(v,axis=0).max())
  print(h,b,n,p,q,abs(e).max(),np.ptp(e,axis=0).max(),flush=True)
  assert np.isfinite(e).all()
  if h==.5:
   rows=[r for r in csv.DictReader(open('scores.csv')) if (r['h'],r['b'],r['L'],r['start'])==('0.5',str(b),'4','0')]
   assert len(rows)==21
   for ideal,val in [(True,p),(False,q)]:
    assert abs(val-max(abs(float(z['peak'])) for z in rows if (z['x']=='ideal')==ideal))<.0001
