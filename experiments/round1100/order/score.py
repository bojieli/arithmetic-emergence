from reader import read, Calibration
from pathlib import Path
import numpy as np,csv

def mask(stride=None,seed=None):
 rng=np.random.default_rng(seed)
 i=0
 js=[0]
 for b in [200,880]:
  while i<b:
   i=min(b,i+(stride or rng.integers(1,13)))
   js.append(i)
 return np.array(js)
masks={f'g{d}':mask(stride=d) for d in [1,7,12,16,20]}
masks.update({str(i):mask(seed=i) for i in range(110000,110032)})
vdir=Path('vectors')
paths=sorted(vdir.glob('*_900_*.npz'))
assert len(paths)==60
cal={p.name:Calibration(np.load(p)['w']) for p in paths if '_rest_' in p.name}
old=Path('../../round1092/persistence/stable')
results=[]
for p in paths:
 f,m,c,_,h,dt=p.stem.split('_')
 w=np.load(p)['w']
 methods={'fixed':cal[f'{f}_rest_A_900_1.25_0.05.npz'],'matched':cal[f'{f}_rest_{c}_900_{h}_{dt}.npz']}
 packets={(k,sign):np.array(list(read(w[ix],sign))).T for k,ix in masks.items() for sign in [False,True]}
 ages={(k,sign,ref):fun(ph[0]) for (k,sign),ph in packets.items() for ref,fun in methods.items()}
 track=np.load(old/p.name)['track']
 assert np.max(abs(packets['g1',False][0]-track[2]))<1.e-9
 x=track[0];tau=np.r_[0,np.cumsum(np.sqrt(1-np.diff(x)**2))]
 target=tau[-1]-tau[200]
 inert=np.sqrt(680**2-(x[-1]-x[200])**2)
 for (k,sign,ref),age in ages.items():
  ix=masks[k];s=np.searchsorted(ix,200)
  phi,amp,ov=packets[k,sign]
  a,b=amp[s:].min(),ov[s:].min()
  usable=(a>.05 and b>.9)
  diff=age[-1]-age[s];ppm=(diff/target-1)*1.e6
  nominal=ages['g1',False,ref]
  bias=(diff-nominal[-1]+nominal[200])/target*1.e6
  errors=((nominal[300:]-nominal[200:-100])/(tau[300:]-tau[200:-100])-1)*1.e6
  delta=phi-packets['g1',False][0][ix]
  results.append(dict(family=f,motion=m,case=c,h=h,dt=dt,mask=k,signed=int(sign),ref=ref,packets=len(ix),target=target,readage=age[-1],actual=tau[-1],launch_ppm=(age[-1]/tau[-1]-1)*1e6,interval=diff,ppm=ppm,inert_ppm=(diff/inert-1)*1.e6,amp=a,overlap=b,usable=int(usable),pass500=int(usable and abs(ppm)<=500),pass100=int(usable and abs(ppm)<=100),extrapolated=int(age[-1]>880 or age[-1]<0),bias=bias,maxagechange=max(abs(age-nominal[ix])),maxphasechange=max(abs(delta)),missedturns=round(-delta[-1]/(2*np.pi)),full_worst100=max(abs(errors))))
with open('ages.csv','w') as f:
 writer=csv.DictWriter(f,fieldnames=results[0]);writer.writeheader();writer.writerows(results)
print('rows',len(results))
for r in results:
 if r['h']=='1.25' and r['dt']=='0.05' and r['mask']=='g1' and not r['signed']:
  print(r['family'],r['case'],r['motion'],r['ref'],*(round(r[k],2) for k in ['ppm','inert_ppm','launch_ppm','full_worst100','readage','overlap','amp','pass500']))
