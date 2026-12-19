import numpy as np
import measure
from pathlib import Path
from scipy.integrate import cumulative_trapezoid
root=Path('../../round1109/isolation/compact')
def fields(n,mode):
 d=np.load(root/(n+'.npz'))
 data=d['nominal']
 p=-np.unwrap(np.arctan2(data[:,1],data[:,0]))
 assert np.all(np.diff(p)>0)
 p-=p[0]
 v=d['params'][3]
 r=1+data[:,4]
 q=data[:,0]+1j*data[:,1]
 if mode==0:rho=np.ones_like(r)
 if mode==1:rho=r
 if mode==2:rho=np.sqrt(r*r+2*abs(q)**2)
 if mode==3:
  full=np.load(root/(n+'-modes.npz'))['nominal']
  assert np.max(abs(full[:,:5]-data))<1e-10
  q2=full[:,5]+1j*full[:,6]
  rho=np.sqrt(r*r+2*(abs(q)**2+abs(q2)**2))
  z=np.exp(2j*np.pi*np.arange(5)/5)
  X=r[:,None]+2*(q[:,None]*z+q2[:,None]*z*z).real
  assert np.max(abs(np.sqrt(np.mean(X*X,axis=1))-rho))<1e-13
  print('q2',n,'max, rms, max rho-approx',abs(q2).max(),np.mean(abs(q2)**2)**.5,max(rho-np.sqrt(r*r+2*abs(q)**2)))
 assert min(rho)>.5
 return p,cumulative_trapezoid(rho,initial=0)*np.sqrt(1-v*v)
measure.load=fields
if __name__=='__main__':
 for ref,name in [('rest','native'),('rest','matched'),('fullrest','axial')]:
  if not all((root/(n+'.npz')).exists() for n in (ref,name)):
   print('pending',name);continue
  if ref=='fullrest':
   err=np.max(abs(np.load(root/'rest.npz')['nominal']-np.load(root/'fullrest.npz')['nominal']))
   print('rest max change',err)
   assert err<1e-8
  for m in range(4 if ref=='fullrest' else 3):
   print(*measure.compare(ref,name,m))
