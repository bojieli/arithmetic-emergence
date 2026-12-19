import sys,numpy as np
sys.path.insert(0,'../../round830/planar')
from grid import solve,audit,c
from ensemble import Vblocks
from collections import defaultdict
m=max(v.shape[1] for v in Vblocks)
assert all(np.max(abs((v*v).sum(1)-v.shape[1]/125))<1e-12 for v in Vblocks)
print("m",m,"threshold d=2",(1.01-1/1.01)**2/(2*m))
def score(n,path):
 A,_,S=solve(n,path)
 audit(n,path,A,S)
 a=np.linalg.eigvalsh(A)
 s=np.sqrt(a)/c
 k=np.trace(A.mean(0))/2
 excess=k/c**2-1
 assert np.trace(np.linalg.inv(A).mean(0))/2<=1/c**2+1e-11
 assert np.linalg.eigvalsh(np.eye(2)/c**2-np.linalg.inv(A).mean(0)).min()>=-1e-10
 rms=np.mean((s-1)**2)**.5
 worst=abs(s-1).max()
 gap=np.sqrt(np.mean((s-1/s)**2))
 assert rms<=gap+1e-12 and gap<=np.sqrt(excess)+1e-10
 peak=0
 for u in np.arange(16)*np.pi/16:
  v=np.array([np.cos(u),np.sin(u)])
  z=(v@A@v)/c**2
  b=np.concatenate([np.linalg.eigvalsh(v.T@(v*z[:,None])) for v in Vblocks])
  peak=max(peak,np.max(abs(np.sqrt(b)-1)))
  assert abs(b.mean()-z.mean())<1e-11
  assert np.max(b+1/b-2)<=2*m*excess+1e-10
  assert np.mean(b+1/b-2)<=np.mean(z+1/z-2)+1e-11
  assert np.mean(1/z)<=1+1e-10
  assert np.mean((z**.5-z**-.5)**2)<=2*excess+1e-10
 return [excess**.5,rms,worst,gap,peak]
for n in [6,8,10]:
 groups=defaultdict(list)
 for row in open(f'../../round830/planar/paths{n}.txt'):
  _,seed,kind,*path=row.split()
  groups[kind].append(score(n,np.array(path,int)))
 for name,x in groups.items():print(n,name,len(x),np.median(x,0))
