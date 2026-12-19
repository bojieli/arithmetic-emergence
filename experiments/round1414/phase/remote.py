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
 runid=int(Path.cwd().name[2:])
 cases={'positive':shifts[:,3]}
 if runid==1383:cases['odd']=(shifts[:,3]-shifts[:,4])/2
 else:cases['weak']=shifts[:,1]
 r,=[r for r in records if r['noise']==1e-6 and r['stop']==30000 and r['eps']==.006]
 assert abs(r['extra']-max(abs(y[:,3])))<1e-9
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
  env=peak(fft(np.log(abs(z[:,0,0]))))
  for mode,x in cases.items():
   f,g=[fft(x[:,i]) for i in range(2)]
   j=peak(f-g)
   u,v=f[j],g[j]
   ratio=u/v
   cos=ratio.real/abs(ratio)
   assert abs(abs(u-v)**2-(abs(u)**2+abs(v)**2-2*cos*abs(u)*abs(v)))<1e-9*(abs(u)+abs(v))**2
   rows.append(dict(run=runid,h=r['h'],dt=r['dt'],beta=int(Path(name).stem.split('_')[4])/100,start=start,mode=mode,peak=freq[j],envelope=freq[env],ordinary=abs(u)*4/(len(t)-1),central=abs(v)*4/(len(t)-1),real=ratio.real,imag=ratio.imag,modulus=abs(ratio),cos=cos))
 return hashlib.sha256(a).hexdigest(),rows
print(json.dumps({n:run(n) for n in names},allow_nan=False))
