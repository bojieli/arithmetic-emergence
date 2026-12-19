import json,subprocess,base64
from pathlib import Path
code="""
import numpy as np,hashlib,json
from measure import mass
from pathlib import Path
a=np.memmap(Path(name).with_suffix('.raw'),mode='r',dtype='<f8',shape=(60001,5,389))
z=a[:,:,5:9].copy().view(complex)-1j*a[:,:,384:388].copy().view(complex)/mass
phi=np.unwrap(np.angle(z),axis=0)
gain=4800/(phi[9600,0]-phi[0,0])
x=((phi-phi[:1])@np.array([gain[0],-gain[1]]))[30000:60000]
u=(x[:,[1,3]]-x[:,[2,4]])*.5
t=np.linspace(-1,1,len(u))
A=np.stack([t,np.ones_like(t)],axis=1)
v=(u-A@np.linalg.lstsq(A,u,rcond=None)[0])*np.hanning(len(u))[:,None]
freq=2*np.pi*np.arange(10,72)/15000
fft=np.exp(-1j*freq[:,None]*np.arange(len(u))*.5)@v
i=np.argmax(abs(fft[:,0]))
print(json.dumps([hashlib.sha256(a).hexdigest(),float(freq[i]),float(abs(fft[i,1]/fft[i,0]))]))
"""
for p in Path('results').glob('*/*.out'):
 d=json.loads(p.read_text())
 encoded=base64.b64encode(('name='+repr(p.name)+'\n'+code).encode()).decode()
 cmd='cd /dev/shm/ae1429 && echo '+encoded+' | base64 -d | OPENBLAS_NUM_THREADS=1 python3'
 sha,peak,ratio=json.loads(subprocess.check_output(['mier-connect','ssh',p.parent.name,'--',cmd],timeout=60))
 assert sha==d['sha256'] and abs(peak-d['frequency'])<1e-10 and abs(ratio-d['ratio'])<1e-7
 print(p.name,peak,ratio,abs(ratio-d['ratio']))
