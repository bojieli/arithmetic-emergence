from pathlib import Path
import numpy as np,json,hashlib,base64
from analyze import panels,terms
def extract(name):
 a=np.memmap(Path(name).with_suffix('.raw'),mode='r',dtype='<f8',shape=(60001,4,2,7))
 w=np.minimum(1,(30000-.5*np.arange(len(a)))/1200)
 out=[]
 for j in range(4):
  q=a[:,j,:,2:]/a[:1,j,:,0,None]
  y=(q[:,1]-q[:,0])*w[:,None]
  out.append([terms(panels(y,c,s)) for c,s in [([989,5888,-928,10496,-4540,10496,-928,5888,989],4/28350),([7,32,12,32,14,32,12,32,7],1/45)]])
 return hashlib.sha256(a).hexdigest(),base64.b64encode(np.array(out,dtype='<f8').tobytes()).decode()
print(json.dumps({n:extract(n) for n in names}))
