import numpy as np
from scipy.interpolate import PchipInterpolator
import sys
sys.path.insert(0,'../../round1108/path')
from scan import scan
h=2/3;t=np.arange(8001)
def ratio(q,o,j,z):
 idx=np.rint(36+(z-o[j-1:j+2])/h).astype(int)
 assert min(idx)>=1 and max(idx)<72
 a,b,c=idx
 k=np.angle(q[j,b+1]*q[j,b-1].conjugate())/(2*h)
 w=np.angle(q[j-1,a]*q[j+1,c].conjugate())/2
 assert 0<w<np.pi/2 and abs(k*h)<np.pi/2
 return k/w
def path(qs,o,E,stop=8000):
 x=np.zeros(stop+1);checks=[]
 for i in range(2,stop):
  if i==2 or (22<=i<=470 and (i-22)%16==0):
   j=1 if i==2 else i-5
   z=h*np.floor(x[j-1]/h+.5)
   assert abs(x[i]-z)<=i-j-1+1e-10 and abs(x[i]-z)+h<=i-j+1e-10
   s=[ratio(q,o,j,z) for q in qs]
   checks.append((i,*s))
   v=np.clip(np.mean(s),-.65,.65)
  e=0.
  if i>=480:
   w=i-480
   assert abs(x[w]-x[i])+160+2*h<480
   a=36+(x[w]-o[w])/h
   j=int(np.floor(a));f=a-j
   assert 1<=j<=70
   e=sum(E[w,j+k]*np.prod([(f-r)/(k-r) for r in range(-1,3) if k!=r]) for k in range(-1,3))
  v=np.clip(v+.007/120**2*e,-.65,.65)
  x[i+1]=x[i]+np.clip(v+.15/120*e,-.65,.65)
 return x,np.array(checks)
def sample(q,x,o):
 a=36+(x-o)/h;j=np.floor(a).astype(int);f=a-j
 assert min(j)>=3 and max(j)<=68
 return sum(q[t,j+k]*np.prod([(f-l)/(k-l) for l in range(-3,5) if k!=l],axis=0) for k in range(-3,5))
def process(tags,v,nominal=False):
 o=h*np.floor(v*t/h+.5)
 qs=[np.load('../../round1166/shared/'+n+'.npz')['q'] for n in tags]
 E=np.mean([np.load('../../round1169/observer/'+n+'.npz')['e'] for n in tags],axis=0)
 if nominal:x=v*t
 else:
  x,s=path(qs,o,E)
  print('first and last updates',s[[0,-1]],'max error position',max(abs(x-o)))
  print('480 local estimates',[ratio(q,o,480,o[480]) for q in qs])
 assert max(abs(x[14:]-x[:-14]))+4*h<14
 u=np.r_[0,np.cumsum(np.sqrt(1-np.diff(x[:-14])**2))]
 P=[]
 for q in qs:
  a=sample(q,x,o)[:-14];z=-np.unwrap(np.angle(a));z-=z[0]
  print('signal',min(abs(a[2000:]))/abs(a[0]),min(np.diff(z)),max(np.diff(z)))
  assert min(abs(a[2000:]))/abs(a[0])>.05 and min(np.diff(z))>0 and max(np.diff(z))<np.pi
  P.append(z)
 return u,P
def test(tags,v):
 for nominal in [True,False]:
  print('nominal',nominal)
  S,a=process(['1159-rest','1148-rest'],0,nominal)
  U,b=process(tags,v,nominal)
  L,W=[PchipInterpolator(p,S,extrapolate=False)(q) for p,q in zip(a,b)]
  for name,y in [('L',L),('W',W),('W-L',U+W-L)]:
   assert np.isfinite(y).all()
   print(name,scan(y,U,1000),'long',scan(y,U,3000)['worst'],'late',scan(y[2000:],U[2000:],1000)['worst'])
if __name__=='__main__':test(sys.argv[1:3],float(sys.argv[3]))
