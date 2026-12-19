from pathlib import Path
import hashlib,json,numpy as np
from measure import mass
def run(name):
 s,h,d,_,_,seed=map(float,Path(name).stem.split('_'))
 a=np.memmap(Path(name).with_suffix('.raw'),mode='r',dtype='<f8',shape=(60001,5,389))
 q=a[:,:,5:9:2]+1j*a[:,:,6:9:2]
 v=a[:,:,384:388:2]+1j*a[:,:,385:388:2]
 z=q-1j*v/mass
 phase=np.unwrap(np.angle(z),axis=0)
 phase-=phase[:1].copy()
 shifts=(phase-phase[:,0:1])/(phase[9600,0]/4800)
 y=shifts[:,:,0]-shifts[:,:,1]
 checks=[]
 records=json.loads(Path(name).read_text())['rows']
 for i,e in [(3,.006),(4,-.006)]:
  r,=[r for r in records if r['eps']==e and r['noise']==1e-6 and r['stop']==30000]
  checks.append(abs(abs(y[:,i]).max()-r['extra']))
  inc=np.diff(phase[:,i],axis=0)
  assert r['core']==bool((abs(z[:,i])/abs(z[0,i])).min()>.05 and inc.min()>0 and inc.max()<np.pi)
 assert max(checks)<1e-9
 amp=np.log(abs(z)/abs(z[0]))
 signal=np.column_stack(((amp[:,3]-amp[:,4])/2,(y[:,3]-y[:,4])/2))
 row=dict(h=h,dt=d,s=s,check=max(checks))
 for k,n in [('early',37201),('late',48601)]:
  w=slice(n,n+11400)
  for j in range(2):
   row[k+'Floor'+str(j)]=float(np.exp(amp[w,0,j].min()))
   row[k+'Scatter'+str(j)]=float(amp[w,0,j].std())
  for j,key in enumerate(['ordinary','central','gap']):
   row[k+key]=float(np.mean(signal[w,j]**2)**.5)
   row[k+key+'Peak']=float(abs(signal[w,j]).max())
 for key in ['ordinary','central','gap']:row[key]=row['late'+key]/row['early'+key]
 return hashlib.sha256(a).hexdigest(),row
print(json.dumps({n:run(n) for n in names},allow_nan=False))
