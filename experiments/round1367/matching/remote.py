from pathlib import Path
import numpy as np, json,hashlib,re
from measure import velocity
def lookup(k):
 return np.fromstring(re.search(k+r'\[125\]=\{([^}]+)',Path('graph.h').read_text())[1],sep=',',dtype=int)
edges=[lookup(k) for k in ['nx','px','ny','py']]
M=4*np.eye(125)
for edge in edges:M[np.arange(125),edge]-=1
U=np.kron(np.eye(25),np.exp(4j*np.pi*np.arange(5)/5)[:,None]/np.sqrt(5))
eig,V=np.linalg.eigh(U.conj().T@M@U/8)
assert abs(M@U@V/8-(U@V)*eig).max()<1e-12
freq=2*np.pi*np.fft.fftfreq(3000,.5)
win=np.hanning(3000)
def power(y):return (abs(np.fft.fft(win[:,None]*y,axis=0))**2)/(3000*(win@win))
def run(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(30001,5,389))
 s,h,d,k,pct,seed=map(float,Path(name).stem.split('_'))
 a0,b0,_,_=np.loadtxt("carriers.txt").reshape(8,4,125)[3]
 rows=[]
 for i in [0,3]:
  for end in [7500,15000]:
   x=a[2*end-3000:2*end,i,134:259]-1
   z=np.fft.rfft(x.reshape(-1,25,5),axis=-1)/5
   w=freq[power(z[:,:,1]).sum(axis=1).argmax()]
   p=power(z[:,:,2]@V.conj())
   total=p.sum()
   assert abs(total/power(z[:,:,2]).sum()-1)<1e-12
   spec=p.sum(axis=1)/total
   bands=p.sum(axis=0).reshape(5,5).sum(axis=1)/total
   j=int(bands.argmax())
   out=dict(h=h,dt=d,seed=int(seed),eps=[0,.006][i//3],end=end,w=w,peak=freq[spec.argmax()],power=total,twice=spec[abs(freq-2*w)<.02].sum(),reverse=spec[abs(freq+2*w)<.02].sum(),slow=spec[abs(freq)<.02].sum(),mass=np.sqrt(eig[5*j]),fraction=bands[j])
   for m,b in enumerate(bands):out['band'+str(m)]=b
   ordinary=x@(a0-1j*b0)/125
   wo=freq[power(ordinary[:,None]).argmax()]
   v=z[:,:,2]*win[:,None]
   u=ordinary*win
   coherence=float(np.sum(abs(u.conj()@v)**2)/(np.vdot(u,u).real*np.vdot(v,v).real))
   assert 0<=coherence<=1+1e-12
   r=json.loads(Path(name).read_text())['rows'][6*i+(1 if end==7500 else 2)]
   assert r['stop']==end
   out.update(pct=int(pct),ordinary=wo,near=total*spec[abs(freq-wo)<.02].sum(),coherence=coherence,absolute=r['drift']*abs(r['charge0']),drift=r['drift'],combined=r['combined'],initial=r['initial'],charge0=r['charge0'])
   rows.append(out)
 return hashlib.sha256(a).hexdigest(),rows
print(json.dumps({n:run(n) for n in names},allow_nan=False))
