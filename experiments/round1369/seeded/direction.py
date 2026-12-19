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
a=np.memmap('1.25_1_0.125_3_1_158.raw',dtype='<f8',mode='r',shape=(30001,5,389))
a0,b0,_,_=np.loadtxt("carriers.txt").reshape(8,4,125)[3]
x=a[27000:30000,0,134:259]-1
z=np.fft.rfft(x.reshape(-1,25,5),axis=-1)[:,:,2]/5
u=x@(a0-1j*b0)/125
v=(win**2*u.conj())@z
P=V[:,:5]@V[:,:5].conj().T
d=P@v;d/=np.linalg.norm(d)
e=P[:,np.argmax(np.diag(P).real-abs(d)**2)]
e=e-d*np.vdot(d,e);e/=np.linalg.norm(e)
modes=np.stack([U@d,U@e])*np.sqrt(125)
assert abs(M@modes.T/8-eig[0]*modes.T).max()<1e-12
assert abs(modes@modes.conj().T/125-np.eye(2)).max()<1e-12
print(json.dumps(dict(sha=hashlib.sha256(a).hexdigest(),fraction=float(np.linalg.norm(P@v)**2/np.linalg.norm(v)**2),real=modes.real.tolist(),imag=modes.imag.tolist())))
