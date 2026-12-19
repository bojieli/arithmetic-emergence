from pathlib import Path
import numpy as np,os
out=Path('aux');out.mkdir(exist_ok=True)
for p in sorted(Path('compact').glob('*_900_*.npz')):
 f=out/p.name
 if f.exists():continue
 d=np.load(p);raw=np.load(p.name);z=raw['z'];W=raw['W'];h=z[1]-z[0]
 t=np.arange(200,901)
 eps=d['energy'][20:]
 v,b=np.polyfit(t[::10],eps,1)
 ii,jj=np.triu_indices(len(eps),20)
 robust=np.median((eps[jj]-eps[ii])/(10*(jj-ii)))
 x=t*v+b
 k=np.searchsorted(z,x)-1
 assert 3<=k.min() and k.max()+4<len(z)
 u=(x-z[k])/h
 y=0
 for a in range(-3,5):
  l=np.prod([(u-j)/(a-j) for j in range(-3,5) if j!=a],axis=0)
  y+=W[t,:,k+a]*l[:,None]
 s=np.linalg.norm(y,axis=1)
 corr=np.sum(y[1:]*y[:-1].conj(),axis=1)/(s[1:]*s[:-1])
 phase=np.r_[0,np.angle(corr).cumsum()]
 rate=np.polyfit(t,phase,1)[0]
 np.savez(str(f)+'.tmp',v=v,robust=robust,amp=min(s)/d['data'][0,1,0],coh=min(abs(corr)),rate=rate)
 os.replace(str(f)+'.tmp.npz',f)
