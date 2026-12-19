"""Independent extraction for large heavy offsets beyond compact ±24 aperture."""
import numpy as np
h=2/3;v=1/np.sqrt(5)
d=np.load('k2heavy.npz');t=np.arange(8001)
x=np.memmap('/dev/shm/r1182/heavy.bin',dtype=float,mode='r')[-8001*721*10:].reshape(8001,721,10)
q=x[:,:,5]+1j*x[:,:,6]
center=h*np.floor(t*v/h+.5)
for name in ['nominal','causal','direct']:
 y=d[name]
 a=360+(y-center)/h
 j=np.floor(a).astype(int);f=a-j
 for p in [4,6]:
  ids=range(1-p,p+1)
  z=sum(q[t,j+k]*np.prod([(f-l)/(k-l) for l in ids if k!=l],axis=0) for k in ids)
  amp=abs(z)/abs(z[0]);step=np.angle(z[:-1]/z[1:])
  print(name,p*2,'minamp',amp[2000:].min(),'minstep',min(step),'minstep2k',min(step[2000:]),'error',max(abs(z-d[name+'q'])))
  if p==4:assert max(abs(z-d[name+'q']))<1e-11
