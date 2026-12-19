import numpy as np,hashlib,json
from pathlib import Path
from measure import mass
def run(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(60001,5,389))
 x=json.loads(Path(name).read_text())
 q=a[:,:,5:9:2]+1j*a[:,:,6:9:2]
 v=a[:,:,384:388:2]+1j*a[:,:,385:388:2]
 z=q-1j*v/mass
 ph=np.unwrap(np.angle(z),axis=0)
 ph-=ph[:1].copy()
 rates=ph[9600,0]/4800
 y=(ph-ph[:,0:1])/rates
 y=y[:,:,0]-y[:,:,1]
 odd=(y[:,1::2]-y[:,2::2])/2
 assert abs(abs(odd[:,0]).max()-x['rows'][3]['fullOdd'])<1e-9
 ref=z[0,1:3]
 new=z[0,3:5] if 'metrics' in x else ref+2j*(v[0,1:3]-v[0,0]).real/mass
 angles=np.angle(new/ref)
 assert abs(angles).max()<.1
 u=angles/rates
 C=float(((u[1,0]-u[1,1])-(u[0,0]-u[0,1]))/2)
 rms=lambda t:float(np.sqrt(np.mean(t*t)))
 norm=rms(odd[30000:,0])
 assert norm>0
 data=dict(C=C,scale=abs(C)/norm,norm=norm)
 if 'metrics' in x:
  delta=odd[30000:,1]-odd[30000:,0]
  data.update(raw=rms(delta)/norm,offset=rms(delta-C)/norm,centered=rms(delta-delta.mean())/norm,ppm=float(abs(delta[2400:]-delta[:-2400]).max()/1200*1e6))
  assert abs(data['raw']-x['metrics']['late'])<1e-9
 return hashlib.sha256(a).hexdigest(),data
print(json.dumps({n:run(n) for n in names},allow_nan=False))
