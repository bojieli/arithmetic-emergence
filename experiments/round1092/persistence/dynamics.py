from pathlib import Path
import numpy as np,csv
def slope(x):
 t=np.arange(len(x));t=t-t.mean()
 return t@x/(t@t)
def read(row):
 family,case,h,dt=[row[k] for k in ('family','case','h','dt')]
 def get(k):return np.load(f'compact/{family}_{k}_{case}_900_{h}_{dt}.npz')['data'][0]
 a,b=get('rest'),get('motion')
 x=b[0];u=np.arange(len(x));v=slope(x[200:])
 f=np.sqrt(1-v*v);r=a[2];g=b[2]
 t=np.arange(-20,21)
 vs=np.pad(np.correlate(x,t,mode='valid')/np.sum(t*t),20,mode='edge')
 omega=np.sqrt(1-vs*vs)
 tau=np.r_[0,np.cumsum((omega[1:]+omega[:-1])/2)]
 raw=r*f
 fixed=np.interp(u*f,u,r)
 proper=np.interp(tau,u,r)
 def compare(y):
  e=g-y
  return np.array([slope(e[200:])/slope(r[200:]),(e[-1]-e[200])/(r[-1]-r[200]),np.ptp(e[200:])/(r[-1]-r[200])])*1e6
 vals=np.stack([compare(y) for y in (raw,fixed,proper)])
 print(family,case,h,dt,'stationary slope vs lag-matched vs proper, col slope/endpoint/range ppm',vals.round(2).tolist())
for r in csv.DictReader(open('pairs.csv')):read(r)
