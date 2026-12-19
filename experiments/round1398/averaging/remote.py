import numpy as np
from math import comb
def solve(trace,h):
 m=8
 X=trace[:,1,:]
 c=X[m:-m]
 a=np.zeros_like(c)
 for k in range(1,m+1):
  w=(-1)**(k+1)*2*comb(2*m,m+k)/(k*k*comb(2*m,m)*.5**2)
  a+=w*(X[m+k:len(X)-m+k]-c+ (X[m-k:len(X)-m-k]-c))
 lap=((10+h)*(trace[m:-m,2]-c)+(10-h)*(trace[m:-m,0]-c))/(10*h*h)
 U=c*c-1
 Y=4*U+16*a/c
 Z=16*lap/c
 w=(1-(np.arange(-6,7)/6)**2)**6
 w/=w.sum()
 def avg(x):return np.lib.stride_tricks.sliding_window_view(x,13,axis=0)@w
 U,Y,Z=map(avg,(U,Y,Z))
 coef,_,rank,_=np.linalg.lstsq(U,np.column_stack((Y,Z)),rcond=3e-6)
 cy,cz=np.hsplit(coef,2)
 y=Y-U@cy
 z=Z-U@cz
 B=np.sum(y*z,axis=0)/np.sum(z*z,axis=0)
 adj=cy-B*cz
 np.fill_diagonal(adj,-np.inf)
 order=np.argsort(adj,axis=0)[::-1]
 weights=np.take_along_axis(adj,order,axis=0)
 gap=float(np.min(weights[3]-weights[4]))
 g=np.zeros((125,125),dtype=bool)
 np.put_along_axis(g,order[:4],True,axis=0)
 ok=gap>=.1 and np.array_equal(g,g.T) and np.all(B>0)
 refit=np.sum((Y-U@g)*Z,axis=0)/np.sum(Z*Z,axis=0) if ok else np.full(125,np.nan)
 ok=bool(ok and np.all(refit>0))
 return g,B,refit,ok,gap,np.linalg.norm(z)/np.linalg.norm(Z)

import json,hashlib,re
from pathlib import Path
def column(g):
 e,U=np.linalg.eigh((4*np.eye(125)-g.astype(float))/8)
 select=abs(e-e[1])<1e-9
 c=U[:,select]@U[0,select]
 return np.sort(c/c[0])
truth=np.zeros((125,125),bool)
for k in ['nx','px','ny','py']:
 idx=np.fromstring(re.search(k+r'\[\d+\]=\{([^}]+)',Path('graph.h').read_text())[1],sep=',').astype(int)
 truth[np.arange(125),idx]=True
reference=column(truth)
def masked(trace,h,width):
 m=8
 X=trace[:,1,:]
 c=X[m:-m]
 a=np.zeros_like(c)
 for k in range(1,m+1):
  w=(-1)**(k+1)*2*comb(2*m,m+k)/(k*k*comb(2*m,m)*.5**2)
  a+=w*(X[m+k:len(X)-m+k]-c+ (X[m-k:len(X)-m-k]-c))
 lap=((10+h)*(trace[m:-m,2]-c)+(10-h)*(trace[m:-m,0]-c))/(10*h*h)
 U=c*c-1
 Y=4*U+16*a/c
 Z=16*lap/c
 w=(1-(np.arange(-width,width+1)/width)**2)**6
 w/=w.sum()
 def avg(x):return np.lib.stride_tricks.sliding_window_view(x,2*width+1,axis=0)@w
 U,Y,Z=map(avg,(U,Y,Z))
 coef,_,rank,_=np.linalg.lstsq(U,np.column_stack((Y,Z)),rcond=3e-6)
 cy,cz=np.hsplit(coef,2)
 y=Y-U@cy
 z=Z-U@cz
 B=np.sum(y*z,axis=0)/np.sum(z*z,axis=0)
 adj=cy-B*cz
 np.fill_diagonal(adj,-np.inf)
 order=np.argsort(adj,axis=0)[::-1]
 weights=np.take_along_axis(adj,order,axis=0)
 g=np.zeros((124,124),dtype=bool)
 np.put_along_axis(g,order[:4],True,axis=0)
 R=Y-U@g
 fit=np.sum(R*Z,axis=0)/np.sum(Z*Z,axis=0)
 err=np.linalg.norm(R-Z*fit,axis=0)
 order=np.argsort(err)
 clean,affected=order[:-4],order[-4:]
 ratio=float(err[order[-4]]/err[order[-5]])
 gap=float((weights[3]-weights[4])[clean].min())
 full=np.zeros((125,125),dtype=bool)
 full[:124,clean]=g[:,clean]
 full|=full.T.copy()
 full[124,affected]=True;full[affected,124]=True
 common=float(np.sum(R[:,clean]*Z[:,clean])/np.sum(Z[:,clean]**2))
 missing=(Y[:,affected]-U@full[:124,affected]-common*Z[:,affected]).mean(axis=1)
 ok=bool((full.sum(axis=0)==4).all() and ratio>2 and gap>.1 and common>0)
 return full,ratio,gap,common,missing,ok,w
def run(name):
 _,h,d,_,_,seed=Path(name).stem.split('_')
 h=float(h);d=float(d);seed=int(seed)
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r').reshape(-1,5,389)
 old=json.loads(Path(name).read_text())['rows']
 rows=[]
 for i in (0,3):
  rng=np.random.default_rng([1298,seed,i,round(h*10),round(d*1e5)])
  perm=rng.permutation(125)
  X=a[:9601,i,9:384].reshape(-1,3,125)[:,:,perm]
  for noise in (1e-6,1e-5):
   x=X[:2401]+rng.uniform(-noise,noise,X.shape)[:2401]
   for width in (6,8,10,12,16):
    g,ratio,gap,B,u,ok,w=masked(x[:,:,:124],h,width)
    expected=truth[np.ix_(perm,perm)]
    exact=bool(np.array_equal(g,expected))
    affected=bool(np.array_equal(g[-1],expected[-1]))
    ref=np.convolve(X[8:2393,1,-1]**2-1,w,'valid')
    rms=float(np.linalg.norm(ref-u)/np.linalg.norm(ref))
    band=float(abs(column(g)-reference).max()) if ok else None
    speed=float(abs(np.sqrt(B/.95)-1)) if B>0 else None
    hit=bool(ok and exact and band<1e-8 and speed<.01 and rms<.01)
    orig=solve(x,h)
    r=old[i*4+2*(noise==1e-5)]
    assert r['accepted']==bool(orig[3]) and r['exact']==bool(orig[3] and np.array_equal(orig[0],expected))
    rows.append(dict(width=width,h=h,dt=d,seed=seed,eps=r['eps'],noise=noise,ratio=ratio,gap=gap,B=B,speed=speed,rms=rms,accepted=ok,affected=affected,exact=exact,band=band,hit=hit))
 return hashlib.sha256(a).hexdigest(),rows
print(json.dumps({n:run(n) for n in names},allow_nan=False))
