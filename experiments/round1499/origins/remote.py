from pathlib import Path
import json,hashlib,numpy as np
def panels(y,c,s):
 return sum(v*y[i:i+60000:8] for i,v in enumerate(c))*s
def terms(z):
 return np.column_stack([z[:,0]+z[:,1],z[:,2]+z[:,3],z[:,4]])
def run(name):
 a=np.memmap(Path(name).with_suffix('.raw'),mode='r',dtype='<f8',shape=(60001,2,7))
 q=a[:,:,2:]/a[:1,:,0,None]
 y=(q[:,1]-q[:,0])*np.minimum(1,(30000-.5*np.arange(len(a)))/1200)[:,None]
 u=terms(panels(y,[989,5888,-928,10496,-4540,10496,-928,5888,989],4/28350))
 v=terms(panels(y,[7,32,12,32,14,32,12,32,7],1/45))
 assert u.shape==v.shape==(7500,3)
 def scan(z):
  c=np.vstack([np.zeros((1,2)),np.cumsum(z[:,:2],axis=0)])
  N=len(c)-1
  result=[]
  for length in range(100,2401,20):
   m=length//4
   # Each shifted tiling includes all full windows and two clipped ends.
   start=np.arange(1-m,N)
   delta=c[np.minimum(start+m,N)]-c[np.maximum(start,0)]
   offsets=start%m
   def aggregate(x):return np.bincount(offsets,weights=x,minlength=m)
   assert np.all(aggregate(np.minimum(start+m,N)-np.maximum(start,0))==N)
   assert max(abs(aggregate(delta[:,j])-c[-1,j]).max() for j in range(2))<1e-11
   S=aggregate(abs(delta).sum(1));T=aggregate(abs(delta.sum(1)));U=abs(c[-1].sum())
   assert (S+1e-12>=T).all() and (T+1e-12>=U).all()
   frac=np.divide(S-T,S-U,out=np.full(m,np.nan),where=S>U)
   result.append((length,frac,float(S[0]),float(T[0])))
  return result
 rows=[]
 for (length,f,s,t),(n,g,_,_) in zip(scan(u),scan(v),strict=True):
  assert length==n
  mask=np.isfinite(f)&np.isfinite(g)
  vals=f[mask]
  row=dict(width=n,undefined=int(len(f)-len(vals)),S=s,T=t,first=float(f[0]) if mask[0] else None)
  if len(vals):row.update(low=float(vals.min()),median=float(np.median(vals)),high=float(vals.max()),majority=float(np.mean(vals>.5)),diff=float(abs(vals-g[mask]).max()))
  rows.append(row)
 return hashlib.sha256(a).hexdigest(),rows
print(json.dumps({n:run(n) for n in names},allow_nan=False))
