import numpy as np,json,hashlib
from pathlib import Path
from measure import mass
def shifts(a):
 q=a[:,:,5:9:2]+1j*a[:,:,6:9:2]
 v=a[:,:,384:388:2]+1j*a[:,:,385:388:2]
 phase=np.unwrap(np.angle(q-1j*v/mass),axis=0)
 phase-=phase[:1].copy()
 t=(phase-phase[:,0:1])/(phase[9600,0]/4800)
 return t[:,:,0]-t[:,:,1]
def run(name):
 path=Path(name).with_suffix('.raw')
 def load(p):
  a=np.memmap(p,dtype='<f8',mode='r',shape=(60001,5,389))
  data=json.loads(p.with_suffix('.out').read_text())
  digest=hashlib.sha256(a).hexdigest()
  assert digest==data['sha256']
  return a,data['rows'],digest
 a,rec,digest=load(path)
 b,_,_=load(Path('../ae1383')/path)
 assert np.array_equal(a[:,0],b[:,0])
 v,u=shifts(a),shifts(b)
 par=(v[:,1]-v[:,2])/2
 perp=(v[:,3]-v[:,4])/2
 odd=(u[:,3]-u[:,4])/2
 rows=[]
 for start,end in [(7500,15000),(15000,30000)]:
  section=slice(2*start,2*end)
  t=np.arange(2*(end-start))*.5
  t-=t.mean()
  freq=np.fft.rfftfreq(len(t),.5)*2*np.pi
  mask=(freq>=.004)&(freq<=.03)
  def fft(x):
   u=x[section]
   return np.fft.rfft((u-u.mean()-t*(t@u)/(t@t))*np.hanning(len(t)))
  def peak(v):return int(np.argmax(abs(v)*mask))
  j=peak(fft(odd))
  r=next(x for x in rec if x['stop']==end)
  for k,x in [('parOdd',par),('perpOdd',perp),('fullOdd',odd),('oddResidual',odd-par-perp)]:
   assert abs(r[k]-max(abs(x[:2*end+1])))<1e-9
  f,p,q=map(fft,[odd,par,perp])
  P,Q=p[j]/f[j],q[j]/f[j]
  rows.append(dict(h=r['h'],dt=r['dt'],beta=int(path.stem.split('_')[4])/100,start=start,peak=freq[j],parallelPeak=freq[peak(p)],perpPeak=freq[peak(q)],parallel=abs(P),perp=abs(Q),pr=P.real,pi=P.imag,qr=Q.real,qi=Q.imag,error=abs(1-P-Q)))
 return digest,rows
print(json.dumps({n:run(n) for n in names},allow_nan=False))
