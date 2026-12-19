from pathlib import Path
import numpy as np,sys
sys.path.insert(0,'../../round1137/spatial')
from score import *
A=read(base)
B=read(Path('../../round1137/spatial/compact'))
folder=Path('../../round1135/confirm/compact')
C=np.array([wave(folder/q)['phase'] for q in ('static','axial')])
def stats(tag,v):
 y=inverse(*v)
 matched=1e6*(fit(v[1])/fit(np.interp(tau,t,v[0]))-1)
 whole=1e6*((y[-1]-y[2000])/(tau[-1]-tau[2000])-1)
 lab=1e6*(fit(v[1])/fit(v[0])/s-1)
 print(tag,'lab, matched, whole, peak1k, peak3k',lab,matched,whole,windows(y)[:4],windows(y,3000)[:4])
 return y,np.array([lab,matched,whole])
def diff(tag,x,y):
 z=tau+x-y
 print(tag,'max 1k 3k, whole',windows(z)[:4],windows(z,3000)[:4],1e6*((z[-1]-z[2000])/(tau[-1]-tau[2000])-1))
a,_=stats('R1123',A)
b,_=stats('R1137',B)
c,_=stats('R1135',C)
P=B+C-A
p,pp=stats('phase forecast',P)
q=b+c-a
print('age forecast',windows(q)[:4],windows(q,3000)[:4],1e6*((q[-1]-q[2000])/(tau[-1]-tau[2000])-1))
diff('phase vs age forecast',p,q)
if not Path('compact/axial.npz').exists():sys.exit()
D=read(Path('compact'))
d,dd=stats('R1155',D)
comparison(Path('compact/rest'),Path('compact/axial'))
diff('actual minus phase forecast',d,p)
diff('actual minus age forecast',d,q)
print('lab matched and whole shifts vs phase forecast',dd-pp)
print('matched and whole pass',np.all(abs((dd-pp)[1:])<.3))
print('phase and age pass',windows(tau+d-p)[0]<1,windows(tau+d-q)[0]<1)
print('peak pass',windows(d)[0]<50)
diff('spatial shift at .025',d,c)
diff('spatial shift at .05',b,a)
diff('time shift at .5',d,b)
diff('time shift at 1',c,a)
for name in ('rest','axial'):
 u=wave(Path('compact')/name)
 print(name,'retention pass',np.median(u['energies'][60:,1])/u['total']>.5,'chirality pass',np.count_nonzero(u['J'][6000::100]>.1)>=20)
for i in [0,1]:
 f=(D-P)[i]
 print('mixed phase',i,np.sqrt(np.mean(f[2000:]**2)),abs(f).max(),f[-1])
for k in [4,2]:
 def joint(A,B,C,D):
  return (2**k*(4*D-B)-(4*C-A))/(3*(2**k-1))
 J=joint(A,B,C,D)
 j,jj=stats('joint exponent '+str(k),J)
 diff('joint phase vs age',j,joint(a,b,c,d))
 j0,jj0=stats('separable exponent '+str(k),joint(A,B,C,P))
 diff('joint minus separable',j,j0)
checks=Path('../../round1141/space/compact/rest')
if checks.with_suffix('.npz').exists():
 r=wave(checks)['phase']
 assert np.allclose(wave(checks)['params'],[8000,.5,.05,0,1])
 print('rest wall+device max phase change',abs(r-B[0]).max())
 diff('rest wall+device',inverse(r,B[1]),b)
