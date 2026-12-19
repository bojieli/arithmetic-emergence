from reader import read,Calibration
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
def proj(w):
 b=w[0]/np.linalg.norm(w[0]);z=w@b.conj()
 return z[:,None],np.abs(z)/np.linalg.norm(w,axis=1)
def write(rows,file):
 with open(file,'w') as f:
  w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
vdir=Path('vectors')
old=Path('../../round1092/persistence/stable')
cal={p.name:Calibration(proj(np.load(p)['w'])[0]) for p in vdir.glob('*_rest_*npz')}
rows=[];geo=[]
for p in sorted(vdir.glob('*_motion_*npz')):
 f,m,c,_,h,dt=p.stem.split('_')
 a=cal[f'{f}_rest_A_900_1.25_0.05.npz'];b=cal[f'{f}_rest_{c}_900_{h}_{dt}.npz']
 w=np.load(p)['w']
 z,rel=proj(w)
 time=np.load(old/p.name)['track'][0]
 for start in [0,200]:
  v=np.diff(time[start:]);mu=v.mean()
  target=np.sqrt(1-v*v).sum()
  inert=len(v)*np.sqrt(1-mu*mu)
  quad=len(v)*np.var(v)/(2*(1-mu*mu)**1.5)
  geo.append(dict(f=f,c=c,h=h,dt=dt,start=start,target=target,inert=inert,mu=mu,sigma=np.std(v),loss=inert-target,approx=quad,ppm=1e6*(inert/target-1)))
 target0=geo[-2]['target']
 for k,ix in masks.items():
  phi=np.r_[0,np.cumsum(np.angle(z[ix[1:],0]*z[ix[:-1],0].conj())%(2*np.pi))]
  if k=='g1':
   full=phi
   assert np.max(abs(full-np.array([p for p,_,_ in read(z)])))<1e-9
  i=np.searchsorted(ix,200)
  e=phi[[i,-1]]
  na=a(e);ma=b(e);s=880/a.x[-1]
  vals=np.array([np.diff(na)[0],np.diff(ma)[0],s*np.diff(e)[0]])/target
  if k=='g1':base=vals
  rows.append(dict(f=f,c=c,h=h,dt=dt,mask=k,projection=rel[ix].min(),amp=(np.linalg.norm(w[ix[i:]],axis=1)/np.linalg.norm(w[0])).min(),fixed=1e6*(vals[0]-1),matched=1e6*(vals[1]-1),constant=1e6*(vals[2]-1),worst=1e6*max(abs(vals-base)),launchturns=round((full[-1]-phi[-1])/(2*np.pi)),intervalturns=round((full[-1]-full[200]-phi[-1]+phi[i])/(2*np.pi))))
write(rows,'projection.csv');write(geo,'geometry.csv')
# two identical order streams at fixed positive rotation. Analytic period exactly 16 samples.
u=np.ones((1,25))/5
ref=np.exp(2j*np.pi*np.arange(16)/16)[:,None]*u
for gap in [4,20]:
 samples=np.arange(45)*gap
 stream=ref[samples%16]
 if gap==4:prev=stream
 assert np.array_equal(stream,prev)
 phase=list(read(stream))[-1][0]
 print('gap',gap,'true age',samples[-1],'read age',phase*16/(2*np.pi))
for c in 'ABCDE':
 sam=[r for r in rows if r['c']==c and r['mask'] not in ('g16','g20')]
 print(c,'projection minimum',min(r['projection'] for r in sam),'largest shift',max(r['worst'] for r in sam))
 for r in sam:
  if r['mask']=='g1':print(r['f'],r['h'],r['dt'],*(round(r[k],2) for k in ['fixed','matched','constant']))
