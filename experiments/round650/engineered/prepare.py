from pathlib import Path
import numpy as np
from scipy.optimize import brentq
root=Path('../../round641/native')
names=['0_0.78765','0_0.78872','0_0.44869','1_0.39459','1_0.406','0_0.39459','0_0.034']
files=[np.load(root/('basis_mixed_1_0.05_'+n+'.npz')) for n in names]
b=np.stack([f['coeff'] for f in files])
g=np.array([f['z'].real for f in files]);P=np.array([f['power'].sum() for f in files])
M=b[:,1:];c0=b[:,0]
A=np.r_[M.real,M.imag]
d=np.r_[c0.real,c0.imag]
def project(x):
 y=x.reshape(2,5,5,5)
 return ((y+np.roll(y[:,::-1,::-1],(1,1),(1,2)))/2).ravel()
a=project(np.linalg.lstsq(A,-d,rcond=1e-11)[0])
v=np.random.default_rng(650).normal(size=250)
v-=np.linalg.lstsq(A,A@v,rcond=1e-11)[0]
norm=1e-5*np.linalg.norm(np.random.default_rng(620).normal(size=250))
u=a+v*np.sqrt(norm**2-a@a)/np.linalg.norm(v)
z=norm*M[3].real/np.linalg.norm(M[3].real)
assert np.max(abs(M@u+c0))<1e-16
assert abs(np.linalg.norm(u)-np.linalg.norm(z))<1e-13
p=Path('../../round629/boundary/mixed_0.bin')
prefix=p.read_bytes()[:2540];base=np.fromfile(p,offset=2540).reshape(2,125,801)
r=np.arange(801)
def onset(c):
 a=abs(c)**2*P/(2*g*18.038)
 def loss(t):return a*np.expm1(2*g*t)
 t=brentq(lambda t:loss(t).sum()-.01,0,20e6)
 return t,loss(t)/.01
for name,q in [('zero',a*0),('even_cancel',a),('even_boost',-a),('full_cancel',u),('full_boost',z)]:
 eps=q.reshape(2,125,1)*np.array([1,.4])[:,None,None]
 x=base+eps*np.exp(-r*r/288)*r
 if name=='zero':x=base
 with open(name+'.bin','wb') as f:
  f.write(prefix);x.tofile(f)
 c=c0+M@q
 scale=.1*(abs(c0)+abs(M@q))
 y=np.maximum(abs(c),scale)
 t,part=onset(y)
 print(name,'norm',np.linalg.norm(q),'linear',round(onset(c)[0]) if 'cancel' not in name else 'unresolved','10pct_floor',round(t),'parts',part.round(4))
 print(' residual',abs(c))
 np.savez(name,coeff=c,pert=q,scale=scale)
assert Path('zero.bin').read_bytes()==p.read_bytes()
