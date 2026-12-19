from test import *
from catalog import jobs
from holdout import launch,check
def one(tag,kind):
 check(tag)
 src,host,h,k,v=jobs[tag]
 with np.load(base/(tag+'.npz')) as f:q,p=f['q'],f['p']
 o=h*np.floor(v*t/h+.5)
 if kind=='phase':
  e=np.load(tag+'.npz')['e']
  p=steer(launch(q,h,o),e,o,h,True)
 if kind=='straight':p=v*t
 assert max(abs(p[480:]-p[:-480]))+160+2*h<480 and max(abs(p[14:]-p[:-14]))+4*h<14
 z=sample(q,36+(p-o)/h)[:-14]
 u=np.r_[0,np.cumsum(np.sqrt(1-np.diff(p[:-14])**2))]
 a=-np.unwrap(np.angle(z));a-=a[0]
 assert min(abs(z[2000:]))>.05*abs(z[0]) and 0<min(np.diff(a))<=max(np.diff(a))<np.pi
 return u,a
for rest,mov in zip(sys.argv[1::2],sys.argv[2::2]):
 for kind in ['straight','mass','phase']:
  S,a=one(rest,kind);U,b=one(mov,kind)
  Y=PchipInterpolator(a,S,extrapolate=False)(b)
  assert np.isfinite(Y).all()
  print(mov,kind,scan(Y,U,1000),'long',scan(Y,U,3000)['worst'])
