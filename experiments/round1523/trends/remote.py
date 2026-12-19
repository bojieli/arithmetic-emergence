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
 full=odd[30000:,0]
 delta=odd[30000:,1]-full
 t=np.arange(len(delta))*.5
 def slope(t,y):
  x=t-t.mean()
  return (x@y)/(x@x)
 def ms(y):return float(y@y/len(y))
 def rms(y):return ms(y)**.5
 b=slope(t,delta)
 line=b*(t-t.mean())
 power=ms(delta)
 assert power>0
 parts=[float(delta.mean()**2)/power,ms(line)/power,ms(delta-delta.mean()-line)/power]
 assert abs(sum(parts)-1)<1e-9
 X,Y=t[:15001],delta[:15001]
 T,Z=t[15001:],delta[15001:]
 slope1=slope(X,Y);slope2=slope(T,Z)
 err=Z-Y.mean()
 m=x['metrics']
 assert abs(rms(delta)/rms(full)-m['late'])<1e-9 and abs(abs(delta).max()-m['lateMax'])<1e-9
 data=dict(full=hashlib.sha256(np.ascontiguousarray(a[:,:3])).hexdigest(),offset=parts[0],trend=parts[1],residual=parts[2],mean=float(delta.mean()),rate=float(b*1e6),first=float(slope1*1e6),second=float(slope2*1e6),zero=rms(Z),constant=rms(err),linear=rms(err-slope1*(T-X.mean())),late=rms(delta)/rms(full),peak=float(abs(delta).max()))
 return hashlib.sha256(a).hexdigest(),data
print(json.dumps({n:run(n) for n in names},allow_nan=False))
