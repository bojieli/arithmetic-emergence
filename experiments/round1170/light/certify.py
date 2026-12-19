"""Independent prefix test of fixed or steered receiver extrema."""
from pathlib import Path
import numpy as np,csv,sys
from scipy.interpolate import PchipInterpolator
def verify(k,folder,tag,v,carrier):
 a,b=[np.load(Path(folder)/'readings'/('k'+str(k)+n+'.npz')) for n in ['rest',tag]]
 m=np.sqrt((2-2*np.cos(k*2*np.pi/5))/8)
 def check(r):
  p=[];T=[]
  n=7987 if r['name']=='causal' else 8001
  t=np.arange(8001)
  for j,d in enumerate([a,b]):
   w=j*v;z=float(r['Z'])
   if r['name'] in ['aligned','zeroed']:
    x=t*w+z*np.sqrt(1-w*w);h=carrier
    y=t*w/h
    u=d['window'];f=(x-h*np.floor(y+.5))/h+(u.shape[1]-1)//2
    W=int(r['sites'])
    i=np.floor(f).astype(int)-W//2+1
    q=u[t[:,None],i[:,None]+np.arange(W)]
    for a0 in range(1,W):
     b0=(f-i)[:,None]-np.arange(W-a0)
     q=((a0-b0)*q[:,:-1]+b0*q[:,1:])/a0
    q=q[:,0]
   else:
    x=d[r['name']];q=d[r['name']+'q']
   x=x[:n];q=q[:n]
   l=-np.unwrap(np.angle(q));l-=l[0]
   if r['name']=='aligned':l-=m*z*w
   p.append(l)
   T.append(np.r_[0,np.cumsum(np.sqrt(1-np.diff(x)**2))])
  y=PchipInterpolator(p[0],T[0])(p[1])
  t=T[1]
  j=np.arange(2000,len(t));i=np.searchsorted(t,t[j]-1000,'right')-1
  ix=i>=2000;i=i[ix];j=j[ix]
  assert int(r['n'])==sum(i-1999)
  for key,s in [('low',-1.),('high',1.)]:
   u=s*(y-(1+float(r[key])*1e-6)*t)
   assert abs(max(u[j]-np.minimum.accumulate(u[2000:])[i-2000]))<1e-7,(key,r)
 rows=list(csv.DictReader(open(Path(folder)/('k'+str(k)+'-receivers.csv'))))
 verified=0
 for row in rows:
  if row['usable']!='True' or row['sites']!='8':continue
  check(row);verified+=1
 print(folder,k,'8-site rows verified',verified)
if __name__=='__main__':
 for i in sys.argv[1:]:
  k=int(i)
  if '1174' in str(Path.cwd()):verify(k,'.','axial' if k==1 else 'heavy',1/np.sqrt(5),2/3)
  else:verify(k,'.','axial' if k==1 else 'wide',.5,10/13)
