from pathlib import Path
exec(Path('analyze.py').read_text().split('def stats(')[0])
def sample(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(38401,5,388))
 u=a[:,2]
 row=json.loads(Path(name).read_text())['rows'][2]
 assert row['lam']==1
 q=u[:,5:9:2]+1j*u[:,6:9:2]
 v=u[:,9:13:2]+1j*u[:,10:13:2]
 r=(u[:,13:].reshape(-1,3,125)[:,1]-1)@proj
 out=[]
 for site,z in [('core',(q-1j*v/mass)[8:-8]),('sensor',r[8:-8]-1j*velocity(r)/mass)]:
  p=np.unwrap(np.angle(z),axis=0)
  delta=p[4800:]-p[2400:-2400]
  assert delta.min()>0
  valid=row['core'] and row['retention']>=.5 and row['charge']<.001 and row['energy']<=1e-5 and (site=='core' or row['far'])
  t=4+1200*(p-p[0])/[480.413,416.719]
  T=np.arange(len(p)-2400)*.5+1204
  for k in range(2):
   e=t[2400:,k]-T
   x=(T-10200)/9000
   residual=e-np.polyval(np.polyfit(x,e,3),x)
   weights=np.hanning(len(T))
   amp=2*abs(np.fft.rfft(residual*weights,262144))/weights.sum()
   freq=np.fft.rfftfreq(262144,.5)
   ids=np.where((freq>=1/2400)&(freq<=1/200)&(amp>np.roll(amp,1))&(amp>np.roll(amp,-1)))[0]
   peaks=sorted([(float(amp[i]),float(1/freq[i])) for i in ids],reverse=True)
   out.append(dict(site=site,k=k,peaks=peaks[:5],period=round(peaks[0][1])))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
