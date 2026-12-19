from pathlib import Path
import sys
sys.path.insert(0,'../../round1114/transfer')
from receiver import *
from itertools import product
w=np.array([52.5,87.5]);a=np.array([.6,.4])*.009208151015845567
probe=np.sum(a*np.exp(-50/w**2))
def integrals(v,ax):
 G=1/np.sqrt(1-v*v);b=1/G if ax else 1.
 i2=i4=grad=0.
 for n in [2,4]:
  for tags in product([0,1],repeat=n):
   j=np.array(tags)
   r2=1/np.sum(w[j]**-2)
   V=b*(2*np.pi*r2)**1.5*np.prod(a[j])
   if n==2:
    i2+=V;grad+=V*r2/np.prod(w[j]**2)
   else:i4+=V
 E=(2*m*m*G**2*i2+(2+(1+v*v)/b**2)*grad)/4+i4*(1-np.cos(4*np.pi/5))/256
 P=v*(m*m*G**2*i2+grad/b**2)/2
 return E,P
for tag in ['rest','native','axial']:
 p=local/tag
 if not p.with_suffix('.npz').exists():continue
 d=wave(p)
 v=d['params'][3];G=1/np.sqrt(1-v*v)
 E,P=integrals(v,tag=='axial')
 np.testing.assert_allclose(d['nominal'][0],[probe/2,0,0,-G*m*probe/2,0],rtol=1e-11,atol=1e-14)
 assert abs(d['total']/E-1)<30e-6
 q=d['q'];z=d['nominal'][:,2]+1j*d['nominal'][:,3]
 d['J']=-4*np.imag(q.conj()*z)/m/probe**2
 print(tag,'launch energy analytic / numerical, momentum, invariant mass',E,d['total'],P,np.sqrt(E*E-P*P))
 print('J0 calibrated',d['J'][0],'min step, max step',min(np.diff(d['phase'])),max(np.diff(d['phase'])))
 print('E50,100,150 fractions',np.median(d['energies'][60:],axis=0)/d['total'])
 if v:comparison(local/'rest',p)
