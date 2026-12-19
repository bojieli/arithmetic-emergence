import sys,csv,numpy as np
from pathlib import Path
from scipy.interpolate import PchipInterpolator
sys.path.insert(0,'../../round1108/path')
from scan import scan
h=10/13;s=np.sqrt(.75);t=np.arange(8001)
def sample(u,pos,v,p):
 center=h*np.floor(t*13*(v*2)/20+.5)
 x=24+(pos-center)/h
 j=np.floor(x).astype(int);f=x-j
 ids=range(1-p,p+1)
 assert min(j)>=p-1 and max(j)<49-p
 return sum(u[t,j+k]*np.prod([(f-l)/(k-l) for l in ids if k!=l],axis=0) for k in ids)
def run(k):
 a='axial' if k==1 else 'wide';tag='k'+str(k)
 m=np.sqrt((2-2*np.cos(2*np.pi*k/5))/8)
 paths=[np.load('readings/'+tag+n+'.npz') for n in ['rest',a]]
 windows=[d['window'] for d in paths]
 for idx,n in enumerate(['rest',a]):
  v=.5*idx
  folder='../../round1165/wide/' if k==2 else ('../rest/' if idx==0 else './')
  x=np.load(folder+'compact/'+n+'-modes.npz')['nominal']
  j=5*(k-1)
  d=paths[idx];u=windows[idx]
  assert max(abs(d['nominalq']-x[:,j]-1j*x[:,j+1]))<1e-11
  assert min(float(d[key]) for key in ['slack','budget','width'])>0
  for name in ['nominal','direct','causal']:
   y=d[name]
   print(tag,n,name,'offset',max(abs(y-v*t)))
   if max(abs(y-v*t))<13:
    assert max(abs(d[name+'q']-sample(u,y,v,4)))<1e-10
 rows=[]
 def measure(mode,Z=0.,p=4):
  N=7987 if mode=='causal' else 8001
  ages=[];phase=[];amp=10**6;lo=10.;hi=0.;speed=0.
  for i,d in enumerate(paths):
   v=.5*i
   if mode in ['aligned','zeroed']:
    pos=t*v+np.sqrt(1-v*v)*Z
    q=sample(windows[i],pos,v,p)
    time=t*np.sqrt(1-v*v)
   else:
    pos=d[mode]
    if p==4:q=d[mode+'q']
    elif max(abs(pos-v*t))<13:q=sample(windows[i],pos,v,p)
    else:return
    time=t*np.sqrt(1-v*v) if mode=='nominal' else np.r_[0,np.sqrt(1-np.diff(pos)**2).cumsum()]
   q=q[:N];speed=max(speed,max(abs(np.diff(pos[:N]))))
   amp=min(amp,min(abs(q[2000:]))/abs(q[0]))
   w=np.angle(q[:-1]/q[1:]);lo=min(lo,min(w));hi=max(hi,max(w))
   phase.append(np.r_[0,w.cumsum()]-(m*v*Z if mode=='aligned' else 0.))
   ages.append(time[:N])
  usable=amp>.05 and lo>0 and hi<np.pi and speed<1
  row=dict(name=mode,Z=Z,sites=2*p,amp=amp,lo=lo,hi=hi,speed=speed,usable=usable)
  rows.append(row)
  if not usable:return
  T=ages[1];Y=PchipInterpolator(phase[0],ages[0],extrapolate=False)(phase[1])
  assert np.isfinite(Y[2000:]).all()
  r=scan(Y,T,1000)
  row.update(r,whole=1e6*((Y[-1]-Y[2000])/(T[-1]-T[2000])-1),long=scan(Y,T,3000)['worst'])
  if not Z or Z!=int(Z):print(tag,mode,Z,p*2,r['worst'],r['i'],r['j'],r['bad'],row['whole'],row['long'])
 for p in [4,6]:
  for mode in ('nominal','direct','causal'):measure(mode,p=p)
  measure('aligned',3.3643224431138092,p)
  measure('zeroed',2.7302774903077784,p)
 for mode in ['aligned','zeroed']:
  for z in range(-8,9):measure(mode,z)
 with open(tag+'-receivers.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
if __name__=='__main__':
 for k in sys.argv[1:]:run(int(k))
