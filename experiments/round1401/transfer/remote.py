from pathlib import Path
import json,hashlib
from estimator import solve
from math import comb
import numpy as np
w=(1-(np.arange(-6,7)/6)**2)**6
w/=w.sum()
D=np.zeros(17)
for k in range(1,9):
 v=(-1)**(k+1)*2*comb(16,8+k)/(k*k*comb(16,8)*.5**2)
 D[8+k]=D[8-k]=v
 D[8]-=2*v
wd=w@np.convolve(w,D)[8:21]
def avg(x,weight=w):return np.lib.stride_tricks.sliding_window_view(x,len(weight),axis=0)@weight
def estimate(X,g,h,noise):
 c=X[8:-8,1]
 U=c*c-1
 t=(U@g-4*U)/16
 F=c*t
 deriv=t-c*c/2
 Y=avg(avg(X[:,1],D)-F)
 cl,cr=(10-h)/(10*h*h),(10+h)/(10*h*h)
 L=cl*avg(X[8:-8,0]-c)
 R=cr*avg(X[8:-8,2]-c)
 variance=noise**2/3
 s=len(Y)*variance*(w@w)
 q=variance*(len(Y)*wd-avg(deriv,w*w).sum(axis=0))
 dot=lambda x,y:(x*y).sum(axis=0)
 ll=dot(L,L)-2*s*cl**2
 rr=dot(R,R)-2*s*cr**2
 lr=dot(L,R)-s*cl*cr
 yl=dot(L,Y)+cl*q
 yr=dot(R,Y)+cr*q
 det=ll*rr-lr**2
 if min(ll.min(),rr.min(),det.min())<=0:return None
 b=np.stack([yl*rr-yr*lr,yr*ll-yl*lr])/det
 return b if b.min()>0 else None
from measure import velocity,mass
a0,b0,a1,b1=np.loadtxt('carriers.txt').reshape(8,4,125)[3]
proj=np.stack([a0+1j*b0,a1+1j*b1],axis=1)/125
def clean_ok(x):
 q=(x[:,1]-1)@proj
 z=q[8:-8]-1j*velocity(q)/mass
 p=np.unwrap(np.angle(z),axis=0)
 steps=np.diff(p[2400:],axis=0)
 return bool(((p[2384]-p[0])>0).all() and steps.min()>0 and steps.max()<np.pi and (abs(z[2400:])/abs(z[0])).min()>.05)
def pool(v):
 small,large=np.median(np.sort(v,axis=0),axis=1)
 return np.where(v<=v[::-1],small,large),float((large-small)/(large+small))
def run(name):
 data=json.loads(Path(name).read_text())['rows']
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(30001,5,388))
 h=data[0]['h'];seed=data[0]['seed'];d=data[0]['dt']
 rows=[]
 for i in range(5):
  rng=np.random.default_rng([1298,seed,3,round(h*10),round(d*1e5)])
  perm=rng.permutation(125)
  X=a[:9601,i,13:].reshape(-1,3,125)[:,:,perm]
  for j,n in enumerate([1e-6,1e-5]):
   old=data[2*i+j]
   obs=X[:2401]+rng.uniform(-n,n,X.shape)[:2401]
   g,_,b,ok,_,_=solve(obs,h,1.)
   assert bool(ok)==old['accepted']
   contrast=old['contrast']
   row=dict(beta=int(Path(name).stem.split("_")[4])/100,h=h,dt=d,seed=seed,noise=n,contrast=contrast,original=old['inferred'],oldJoint=old['joint'],accepted=old['accepted'],valid=False,local=None,effective=None,hit=False,joint=False)
   for label in ('pooled','both'):
    row.update({label:False,label+'Joint':False,label+'Split':None,label+'Error':None})
   if ok:
    valid_ref=clean_ok(a[:,i,13:].reshape(-1,3,125))
    right=np.where((round(10/h)+perm//5)%2,contrast,-contrast)
    local=.95/(1+np.stack([-right,right]))
    def errors(v):
     return float(abs(np.sqrt(v/local)-1).max()),float(abs(np.sqrt((2/(1/v[0]+1/v[1]))/.95)-1).max())
    le,he=errors(b)
    assert abs(le-old['local_error'])<1e-7 and abs(he-old['effective_error'])<1e-7
    corrected=estimate(obs,g,h,n)
    timing=valid_ref and old['bands'] and old['readable'] and old['error']<.05 and max(old['pair'],old['individual'])<=.0005
    if corrected is not None:
     le,he=errors(corrected)
     hit=old['exact'] and max(le,he)<.01
     timing=valid_ref and old['bands'] and old['readable'] and old['error']<.05 and max(old['pair'],old['individual'])<=.0005
     assert old['joint']==bool(old['inferred'] and timing and old['physical'])
     row.update(valid=True,local=le,effective=he,hit=hit,joint=bool(hit and timing and old['physical']))
    for label,v in [('pooled',b),('both',corrected)]:
     if v is None:continue
     estimate_,split=pool(v)
     error=max(errors(estimate_))
     hit=bool(error<.01 and old['exact'])
     row.update({label:hit,label+'Joint':bool(hit and timing and old['physical']),label+'Split':split,label+'Error':error})
   rows.append(row)
 return hashlib.sha256(a).hexdigest(),rows
print(json.dumps({n:run(n) for n in names},allow_nan=False))
