import numpy as np,json,hashlib
from pathlib import Path
from measure import mass
def run(name):
 records=json.loads(Path(name).read_text())['rows']
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(60001,5,389))
 q=a[:,:,5:9:2]+1j*a[:,:,6:9:2]
 v=a[:,:,384:388:2]+1j*a[:,:,385:388:2]
 z=q-1j*v/mass
 phase=np.unwrap(np.angle(z),axis=0)
 phase-=phase[:1].copy()
 shifts=(phase-phase[:,0:1])/(phase[9600,0]/4800)
 y=shifts[:,:,0]-shifts[:,:,1]
 plus,minus=y[:,3],y[:,4]
 odd,even=(plus-minus)/2,(plus+minus)/2
 checks=[]
 for r in records:
  if abs(r['eps'])!=.006 or r['noise']!=1e-6 or r['stop']<15000:continue
  n=r['stop']*2+1
  x=plus if r['eps']>0 else minus
  checks.extend(abs(r[k]-v) for k,v in [('extra',max(abs(x[:n]))),('end_shift',x[n-1]),('odd',max(abs(odd[:n]))),('even',max(abs(even[:n])))])
 assert len(checks)==16 and max(checks)<1e-9
 from measure import velocity
 a0,b0,a1,b1=np.loadtxt('carriers.txt').reshape(8,4,125)[3]
 proj=np.stack([a0+1j*b0,a1+1j*b1],axis=1)/125
 t=np.arange(30000,59992)*.5
 t-=t.mean()
 w=np.fft.rfftfreq(len(t),.5)*2*np.pi
 def fft(u):
  return np.fft.rfft((u-u.mean()-t*(u@t)/(t@t))*np.hanning(len(t)))
 def peak(f):return int(np.argmax(abs(f)*((w>=.004)&(w<=.03))))
 ref=fft(odd[30000:59992])
 j=peak(ref)
 rates=phase[9600,0]/4800
 rows=[]
 h=r['h']
 for shell,radius in enumerate([h,10-h,10,10+h]):
  x=q[29992:-1,3:5] if not shell else (a[29992:-1,3:5,9+125*(shell-1):9+125*shell]-1)@proj
  zz=x[8:-8]-1j*velocity(x)/mass
  assert np.min(abs(zz))>0 and np.min(np.angle(zz[1:]/zz[:-1]))>0
  p=np.unwrap(np.angle(zz),axis=0)/rates
  diff=(p[:,0]-p[:,1])/2
  f=fft(diff[:,0]-diff[:,1])
  k=peak(f)
  ratio=f[j]/ref[j]
  rows.append(dict(h=h,dt=r['dt'],beta=int(Path(name).stem.split('_')[4])/100,radius=radius,ref=w[j],peak=w[k],bins=abs(k-j),real=ratio.real,imag=ratio.imag,modulus=abs(ratio),error=abs(ratio-1)))
 return hashlib.sha256(a).hexdigest(),rows
print(json.dumps({n:run(n) for n in names},allow_nan=False))
