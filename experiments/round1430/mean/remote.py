from pathlib import Path
import json,hashlib,numpy as np
def compute(a):
 t=np.arange(60001)*.5
 w=np.minimum(1,(30000-t)/1200)
 q=(a[:,:,:2]-a[:1,:,:2])/a[:1,:,0,None]
 y=w[:,None,None]*a[:,:,2:]/a[:1,:,0,None]
 def panel(u,coeff,scale):
  n=len(coeff)-1
  return sum(c*u[i:i+len(u)-1:n].sum(axis=0) for i,c in enumerate(coeff))*scale
 nc=panel(y,[989,5888,-928,10496,-4540,10496,-928,5888,989],4/28350)
 bo=panel(y,[7,32,12,32,7],1/45)
 mean=panel(q[-2401:],[989,5888,-928,10496,-4540,10496,-928,5888,989],4/(28350*1200))
 trap=(q[-2401:-1]+q[-2400:]).mean(axis=0)/2
 mix=np.array([[1,1],[1,1],[1,0],[1,0],[0,1]])
 rows=[]
 for label,coef in [('zero',[1,0]),('probe',[0,1]),('excess',[-1,1])]:
  c=np.array(coef)
  v=c@nc
  ref=c@mean
  den=abs(q[:,1]*c[1]+q[:,0]*c[0]).max(axis=0)
  err=abs(v@mix-ref)/np.maximum(den,1e-15)
  quad=abs((v-c@bo)@mix)/np.maximum(den,1e-15)
  rows.append(dict(label=label,net=ref[0],core=ref[1],trap=(c@trap)[0],inside=v[0]+v[1],outside=v[2]+v[3],cubic=v[0]+v[2],quartic=v[1]+v[3],flux=v[4],cancel=abs(v[:4]).sum()/max(abs(ref[0]),1e-15),globalErr=err[0],coreErr=err[1],globalQuad=quad[0],coreQuad=quad[1],flag=bool(max(*err,*quad)>.01)))
 return rows
def run(name):
 a=np.memmap(Path(name).with_suffix('.raw'),mode='r',dtype='<f8',shape=(60001,2,7))
 return hashlib.sha256(a).hexdigest(),compute(a)
print(json.dumps({n:run(n) for n in names},allow_nan=False))
