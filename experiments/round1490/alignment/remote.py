from pathlib import Path
import hashlib,json,numpy as np
for name,hsh in files.items():assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==hsh
def align(ref,trial,eta):
 mask=np.ones((125,125),dtype=bool)
 for j in range(2401):
  mask &= abs(ref[j,:,None]-trial[j,None,:])<=2*eta+1e-10
  counts=mask.sum(axis=1)
  if counts.min()==0:return None,None
  if counts.max()==1:
   idx=mask.argmax(axis=1)
   if len(np.unique(idx))==125:return j/2,idx
   return None,None
 return None,None
def run():
 arms={};rows=[];maxdelta=0.
 for arm,name in enumerate(names):
  _,hs,ds,_,probe,ss=Path(name).stem.split('_')
  h=float(hs);d=float(ds);seed=int(ss)
  assert int(probe)==arm+1
  raw=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(9601,5,388))
  assert hashlib.sha256(raw).hexdigest()==hashes[name]
  maxdelta=max(maxdelta,float(abs(raw[:2401,1:,13:]-raw[:2401,:1,13:]).max()))
  assert maxdelta<1e-10
  for i in range(5):
   tag=[0,1,2,5,6][i]+(2 if arm and i in (1,2) else 0)
   rng=np.random.default_rng([1340,seed,3,round(h*10),round(d*1e5)])
   perm=rng.permutation(125)
   if i:rng=np.random.default_rng([1470,seed,tag,round(h*10),round(d*1e5)])
   X=raw[:,i,13:].reshape(-1,3,125)[:,:,perm]
   for noise in [1e-6,1e-5]:
    observed=X+rng.uniform(-noise,noise,X.shape)
    digest=hashlib.sha256(observed.tobytes()).hexdigest()
    if (noise,tag) in arms:
     assert digest==arms[noise,tag]
     continue
    arms[noise,tag]=digest
    if not tag:
     if noise==1e-6:controls={}
     controls[noise]=observed[:2401].copy()
     continue
    for shell in range(3):
     scramble=np.random.default_rng([1490,seed,round(h*10),round(d*1e5),tag,shell]).permutation(125)
     orig=observed[:,shell]
     shuffled=orig[:,scramble]
     time,order=align(controls[noise][:,shell],shuffled[:2401],noise)
     exact=order is not None and np.array_equal(scramble[order],np.arange(125))
     identical=order is not None and shuffled[:,order].tobytes()==orig.tobytes()
     rows.append(dict(noise=noise,tag=tag,shell=shell,time=time,exact=exact,identical=identical))
 assert len(rows)==36
 return dict(seed=seed,h=h,dt=d,delta=maxdelta,rows=rows)
print(json.dumps(run(),allow_nan=False))
