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
  for length in (300,600,1200):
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
 def remove(z):
  f=np.fft.rfftfreq(len(z),d=4)
  def band(l,h):return (f>=1/h)&(f<=1/l)
  short=band(17.5,18.8);mid=band(110,130)
  spec=np.fft.rfft(z[:,:2],axis=0)
  rows={}
  for key,mask in dict(full=f<0,short=short,middle=mid,both=short|mid,long=band(480,720)).items():
   x=np.fft.irfft(spec*(~mask[:,None]),axis=0)
   assert abs(x.sum(0)-z[:,:2].sum(0)).max()<1e-10
   rows[key]=[float(np.median(t[1])) for t in scan(x)]
  return rows
 return hashlib.sha256(a).hexdigest(),[remove(u),remove(v)]
print(json.dumps({n:run(n) for n in names},allow_nan=False))
