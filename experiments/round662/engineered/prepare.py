from pathlib import Path
import numpy as np
from scipy.optimize import brentq,minimize_scalar
files=sorted([np.load(p) for p in Path('.').glob('basis_*.npz')],key=lambda a:-a['z'].real)
assert len(files)==10
g=np.array([f['z'].real for f in files]);P=np.array([f['power'].sum() for f in files])
b=np.stack([f['coeff'] for f in files]);M=b[:,1:];c0=b[:,0]
rng=1e-5*np.random.default_rng(620).normal(size=250)
B=np.linalg.norm(rng)
def optimal(norm):
 def u(theta):
  v=(M[0]*np.exp(-1j*theta)).real
  return norm*v/np.linalg.norm(v)
 def fun(theta):return -((c0[0]+M[0]@u(theta))*np.exp(-1j*theta)).real
 t=min(np.arange(1024)*(2*np.pi/1024),key=fun)
 return u(minimize_scalar(fun,bounds=(t-.01,t+.01),method='bounded').x)
A=np.r_[M[:5].real,M[:5].imag]
d=np.r_[c0[:5].real,c0[:5].imag]
a=np.linalg.lstsq(A,-d,rcond=1e-11)[0]
print('modes',g,'minnorm ratio',np.linalg.norm(a)/B)
v=np.random.default_rng(662).normal(size=250)
v-=np.linalg.lstsq(A,A@v,rcond=1e-11)[0]
cancel=a+v*np.sqrt(B**2-a@a)/np.linalg.norm(v)
p=Path('../../round629/boundary/weak_0.bin')
prefix=p.read_bytes()[:2540];base=np.fromfile(p,offset=2540).reshape(2,125,801)
r=np.arange(801)
def onset(c):
 z=abs(c)**2*P/(2*g*11.1054)
 def loss(t):return z*np.expm1(2*g*t)
 return np.array([brentq(lambda t:loss(t).sum()-q,0,1e9) for q in [1e-5,1e-4,1e-3,1e-2]])
for name,q in [('zero',a*0),('seed620',rng),('boost',optimal(B)),('cancel',cancel),('boost10',optimal(10*B)),('minimum',a),('opposite',-a)]:
 eps=q.reshape(2,125,1)*np.array([1,.4])[:,None,None]
 x=base+eps*np.exp(-r*r/288)*r
 assert np.all(np.isfinite(x))
 if name=="zero":assert np.array_equal(x,base);x=base
 with open(name+'.bin','wb') as f:
  f.write(prefix);x.tofile(f)
 c=c0+M@q
 floor=.1*(abs(c0)+abs(M@q))
 print(name,'norm',np.linalg.norm(q),'peak',abs(eps).max(),'c',abs(c[0]),'t',np.round(onset(np.maximum(abs(c),floor))).astype(int))
 np.savez(name,coeff=c,pert=q,scale=floor)
assert Path('zero.bin').read_bytes()==p.read_bytes()
assert abs(abs(c0[0]+M[0]@rng)-8.0868406e-7)<1e-13
assert np.linalg.norm((c0+M@cancel)[:5])<1e-15
assert abs(np.linalg.norm(cancel)-B)<1e-15
