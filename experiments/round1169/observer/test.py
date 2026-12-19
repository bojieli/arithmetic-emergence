from pathlib import Path
import numpy as np,sys
from scipy.interpolate import PchipInterpolator
sys.path.insert(0,'../../round1108/path')
from scan import scan
t=np.arange(8001)
base=Path('../../round1166/shared')
def steer(speeds,E,origin,h,cubic):
 p=np.zeros(len(origin))
 v=np.mean(speeds)
 for i in range(2,len(origin)-1):
  e=0
  if i>=480:
   w=i-480
   a=36+(p[w]-origin[w])/h
   j=int(np.floor(a));f=a-j
   assert 1<=j<=70
   z=E[w]
   e=(1-f)*z[j]+f*z[j+1]
   if cubic:
    e=(-f*(f-1)*(f-2)*z[j-1]+3*(f+1)*(f-1)*(f-2)*z[j]-3*(f+1)*f*(f-2)*z[j+1]+(f+1)*f*(f-1)*z[j+2])/6
  v=min(.65,max(-.65,v+.007/120**2*e))
  p[i+1]=p[i]+min(.65,max(-.65,v+.15/120*e))
 return p
def sample(q,x):
 j=np.floor(x).astype(int);f=x-j
 assert min(j)>=3 and max(j)<=68
 return sum(q[t,j+k]*np.prod([(f-l)/(k-l) for l in range(-3,5) if k!=l],axis=0) for k in range(-3,5))
def process(tags,v,h,cubic):
 origin=h*np.floor(v*t/h+.5)
 Q=[];E=[];P=[];speeds=[]
 for k,tag in enumerate(tags,1):
  with np.load(base/(tag+'.npz')) as d:q=d['q'];P.append(d['p'])
  Q.append(q)
  with np.load(tag+'.npz') as d:E.append(d['e'])
  m=np.sqrt((2-2*np.cos(2*k*np.pi/5))/8)
  s=np.angle(q[0,37]*q[0,35].conj())/(2*h)
  speeds.append(s/np.hypot(s,m))
 check=[np.max(abs(steer(s,e,origin,h,cubic)-p)) for s,e,p in zip(speeds,E,P)]
 p=steer(speeds,(E[0]+E[1])/2,origin,h,cubic)
 slack=min(480-160-2*h-abs(p[480:]-p[:-480]))
 lag=min(14-4*h-abs(p[14:]-p[:-14]))
 print('checks',*check,'max path difference',max(abs(p-np.mean(P,axis=0))),'slack',slack,lag,'position margin',80-2*h-max(abs(p-origin)))
 assert min(lag,slack)>0 and max(abs(p-origin))+2*h<80 and max(abs(np.diff(p)))<=.650001
 R=np.r_[0,np.cumsum(np.sqrt(1-np.diff(p[:-14])**2))]
 phi=[]
 for q in Q:
  a=sample(q,36+(p-origin)/h)[:-14]
  z=-np.unwrap(np.angle(a));z-=z[0]
  assert min(abs(a[2000:]))/abs(a[0])>=.05 and min(np.diff(z))>0 and max(np.diff(z))<np.pi
  phi.append(z)
 return R,phi
def run(v,h,rest,moving):
 for cubic in [True,False]:
  print(v,h,cubic,flush=True)
  S,a=process(rest,0,h,cubic);U,b=process(moving,v,h,cubic)
  L,W=[PchipInterpolator(p,S,extrapolate=False)(q) for p,q in zip(a,b)]
  for name,r in [('L',L),('W',W),('W-L',W-L+U)]:
   assert np.isfinite(r).all()
   c=scan(r,U,1000);f=scan(r,U,3000)
   print(name,'whole',round(1e6*((r[-1]-r[2000])/(U[-1]-U[2000])-1),4),'peak',round(c['worst'],5),c['i'],c['j'],c['bad'],c['n'],'long',round(f['worst'],5))
if __name__=='__main__':
 run(.5,.5,['1141-rest','1147-rest'],['1141-axial','1147-wide'])
 run(.3,.5,['1141-rest','1147-rest'],['1137-axial','1138-axial'])
 run(.5,2/3,['1159-rest','1148-rest'],['1159b-wide','1148-wide'])
 run(.3,2/3,['1159-rest','1148-rest'],['1159-axial','1148-axial'])
