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
  for i in (0,1):
   un=fft(np.log(abs(z[:,0,i])))
   amp=fft(np.log(abs(z[:,3,i]/z[:,4,i]))/2)
   ph=fft((phase[:,3,i]-phase[:,4,i])/2)
   ratio=ph[j]/amp[j]
   rows.append(dict(h=r['h'],dt=r['dt'],beta=int(Path(name).stem.split('_')[4])/100,carrier=i,start=start,peak=freq[j],unforced=freq[peak(un)],amplitude=freq[peak(amp)],bins=abs(peak(un)-j),amp=abs(amp[j]),ph=abs(ph[j]),real=ratio.real,imag=ratio.imag,distance=min(abs(ratio-1j),abs(ratio+1j))))
 return hashlib.sha256(a).hexdigest(),rows
print(json.dumps({n:run(n) for n in names},allow_nan=False))
