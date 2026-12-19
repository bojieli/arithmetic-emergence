from pathlib import Path
import numpy as np
f=Path('reduce.py').read_text()
s=f[f.index(' ft='):f.index(' e=np.array')]
exec('def test(E,z,L,n,h,m):\n'+s+' return s')
rng=np.random.default_rng(1092)
for h in [1.,1.25]:
 n,m,L=3,68,201
 z=(np.arange(L)-L//2)*h
 e=rng.random((n,m,L))
 a=test(e,z,L,n,h,m)
 for idx in (0,5,30,100,190,200):
  r=np.arange(m)*h
  w=np.pi*h*np.maximum(0,np.minimum((r[:,None]+h/2)**2,36**2-np.minimum(abs(z-z[idx]),L*h-abs(z-z[idx]))**2)-np.maximum(r[:,None]-h/2,0)**2)
  b=(w*e).sum((1,2))
  assert np.allclose(b,a[:,idx],rtol=1e-13)
exec(Path("score.py").read_text().split("rows=[]")[0])
T=np.arange(901);ones=np.ones_like(T)
def data(v):return dict(data=np.array([[T*v,ones,.4*np.sqrt(1-v*v)*T,ones]]*2))
d=clocks(data(0.),data(.5))
print({k:v for k,v in d.items() if 'ppm' in k})
assert abs(d['ppm'])<1e-6 and abs(d['age_ppm'])<1e-6
