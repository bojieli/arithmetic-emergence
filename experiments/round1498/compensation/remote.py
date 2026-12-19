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
 return hashlib.sha256(a).hexdigest(),[z.reshape(300,25,3).sum(1).tolist() for z in (u,v)]
print(json.dumps({n:run(n) for n in names},allow_nan=False))
