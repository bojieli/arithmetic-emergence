import csv, numpy as np
from scipy.interpolate import PchipInterpolator
from pathlib import Path
from functools import lru_cache
t=np.arange(8001);s=np.sqrt(.91)
@lru_cache(None)
def get(step,tag):
 path=Path('compact') if step==.5 else Path('../../round1128/width/compact')
 u=np.load(path/(tag+'-modes.npz'))['nominal']
 q=u[:,5]+1j*u[:,6]
 phi=-np.unwrap(np.angle(q));phi-=phi[0]
 return phi
def verify(p,q,age,tau,r):
 lo,hi=[float(r[x]) for x in ['low','high']]
 gap=int(r.get('gap',1000))
 j=np.arange(2000,len(age));i=np.searchsorted(tau,tau[j]-gap,'right')-1
 ix=i>=2000;i=i[ix];j=j[ix]
 assert i.size and sum(i-1999)==int(r['n'])
 for sign,val in [(-1,lo),(1,hi)]:
  curve=sign*(age-(1+val*1e-6)*tau)
  excess=curve[j]-np.minimum.accumulate(curve[2000:])[i-2000]
  assert max(abs(np.max(excess)),0)<1e-6,(r,max(excess))
 x=int(r['i']);y=int(r['j'])
 assert abs((age[y]-age[x])/(tau[y]-tau[x])*1e6-1e6-float(r['worst']))<1e-5
for r in csv.DictReader(open('rates.csv')):
 p=get(float(r['rest_h']),'rest');q=get(float(r['moving_h']),'axial')
 age=PchipInterpolator(p,t)(q)
 verify(p,q,age,t*s,r)
print('verified nominal and mixed rates')
for r in csv.DictReader(open('offset.csv')):
 z=int(r['Z'])
 p,q=[np.load('offsets/'+r['grid']+tag+'.npz')['q'][z+8] for tag in ['rest','axial']]
 def accum(d):return np.r_[0,np.cumsum(np.angle(d[:-1]*d[1:].conj()))]
 P=accum(p);Q=accum(q)
 if r['mode']=='aligned':Q-=.3*z*np.sqrt((2-2*np.cos(4*np.pi/5))/8)
 age=PchipInterpolator(P,t)(Q)
 verify(P,Q,age,t*s,r)
print('verified all offset rates')
