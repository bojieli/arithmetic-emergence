from run import *
from scipy.interpolate import PchipInterpolator
import csv
t=np.arange(1441)/8
def load(j,r,k,s,c):
 with np.load(name(j,r,k,s,c)) as dat:q=dat['q']
 z=q[:,1]-1j*q[:,2];ph=np.unwrap(np.angle(z/z[0]))
 assert np.all((np.diff(ph)>0)&(np.diff(ph)<np.pi)) and min(abs(z/z[0]))>.05
 return ph
def age(j,r,k,s,u,v):
 v=PchipInterpolator(load(j,r,k,-1,u),t,extrapolate=False)(load(j,r,k,s,v))
 assert np.isfinite(v).all()
 return v
out=[]
for s,b in enumerate(speeds):
 tau=t*np.sqrt(1-b*b)
 i,l=np.triu_indices(len(t),k=int(np.ceil(20/(tau[1]-tau[0]))))
 for case,(u,v) in dict(both=(1,1),tilt2=(0,2),rigid=(0,0)).items():
  def err(j,r):
   x,y=[age(j,r,k,s,u,v)-tau for k in (1,2)]
   return np.array([x,y,y-x])
  fine=err(3,0)
  tests={'smooth':fine,'gridDiff':fine-err(2,0)}
  assert name(4,8,2,s,2).exists()
  f=err(4,8);c=err(3,8)
  tests.update(extrap=(4*f-c)/3,residual=(4*f-c)/3-fine,lattice=f)
  if s==1:tests.update(halfStep=err(3,16)-err(3,8))
  def peak(x):
   y=(x[l]-x[i])*1e6/(tau[l]-tau[i])
   return y[abs(y).argmax()]
  for label,w in tests.items():
   a,d,e=map(peak,w)
   print(round(b,4),case,label,*[round(z,4) for z in (a,d,e)])
   out.append(dict(beta=b,case=case,estimate=label,first=a,second=d,pair=e))
with open('limit.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=out[0]);w.writeheader();w.writerows(out)
