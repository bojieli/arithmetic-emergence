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
  widths=set(range(100,1201,20))|set(range(240,361,4))
  for length in sorted(widths|{2*w for w in widths}):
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
   result.append((length,frac,S,T,U))
  return {p[0]:p for p in result},sorted(widths)
 def calc(z):
  parts,widths=scan(z);rows=[]
  for w in widths:
   (_,f,S,T,U),(_,g,X,Y,_)=parts[w],parts[2*w]
   f,S,T=[np.tile(v,2) for v in (f,S,T)]
   s=S-X;t=T-Y
   assert min(s.min(),t.min())>-1e-11
   a=(t-s)/(S-U);b=g*s/(S-U)
   assert abs(g-f-a-b).max()<1e-9
   rows.append(list(map(float,[w,np.median(f),np.median(g),np.mean(t>s),np.mean(g-f),np.mean(a),np.mean(b),np.mean(S-T),np.mean(X-Y),np.mean(s),np.mean(t)])))
  return rows
 return hashlib.sha256(a).hexdigest(),[calc(u),calc(v)]
print(json.dumps({n:run(n) for n in names},allow_nan=False))
