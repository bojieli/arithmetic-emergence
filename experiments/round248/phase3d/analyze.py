from config import *
from array import array
import cmath
points=[(x,w) for x in range(3) for w in range(7)]
def run(key):
 n,d=cases[key];T=20*d
 order=trials()
 raw=array('d');raw.frombytes(Path(key+'.bin').read_bytes())
 if sys.byteorder!='little':raw.byteswap()
 stride=3*n+42*(n//5)
 assert len(raw)==stride*T+2100*len(order)
 assert [tuple(map(int,x.split()[1:])) for x in Path(key+'.log').read_text().splitlines() if x.startswith('trial ')]==order
 def profile(x,w,axis):
  width=n if axis==0 else n//5
  start=n*x if axis==0 else 3*n+((axis-1)*21+x*7+w)*width
  return [raw[i*stride+start:i*stride+start+width] for i in range(T)]
 def observe(m,r,j,x,w):
  l,th,v,_=clock(d,r)
  off=stride*T+order.index((m,r,j))*2100+(x*7+w)*100
  u=z=0j
  for h in range(25):
   a,b,c,g=raw[off+4*h:off+4*h+4]
   basis=v[(h%5-2+j)%5]*cmath.exp(-2j*pi*r*j*(h//5-2)/5)
   u+=basis*complex(a,b);z+=basis*complex(c,g)
  amp=(z-u*l.conjugate())/(l-l.conjugate())/(5*.125*sum(t*t for t in v))
  return -cmath.phase(amp*cmath.exp(5j*d*th))/(5*d*th)
 def predict(P,r,axis):
  l,th,v,lam=clock(d,r)
  L=len(P[0]);K=K0/d**2;H=1+K0-K
  if axis==1:K,H=H+K/25,0.
  elif axis==2:K=H=0.
  q,w=1.,l
  y=z=[0j]*L
  for t,p in enumerate(P):
   a=2+.04*(fp(t)-lam-2*(K+H))
   b=.08*lam*q
   y,z=[a*h-z[i]+.04*(K*(y[i-1]+y[(i+1)%L])+H*(y[(i-5)%L]+y[(i+5)%L]))+b*p[i] for i,h in enumerate(y)],y
   q,w=(2+.04*(fp(t)-lam))*q-w,q
  den=w-l.conjugate()*q
  return [-((b-l.conjugate()*a)/den).imag/(5*d*th) for a,b in zip(y,z)]
 vac=max(abs(observe(0,r,2,x,w)) for r in (1,2) for x,w in points)
 assert vac<1.e-10
 data={}
 for x in range(3):
  W=profile(x,0,0)
  for r in (1,2):
   axial=predict(W,r,0)
   for w in range(7):
    i=w*30*d;z=[v[i] for v in W]
    local=predict([[a] for a in z],r,2)[0]
    assert all(abs(v[0]-z[t])<1.e-16 for a in (1,2) for t,v in enumerate(profile(x,w,a)))
    dx,dy=[predict(profile(x,w,a),r,1)[0]-local for a in (1,2)]
    values=[observe(1,r,j,x,w) for j in range(5)]
    mean=fsum(values)/5
    proxy=-fsum(s*soft[t%4]**2 for t,s in enumerate(z))/(sum(a*a for a in soft)*T/4)
    data[f'{x}/{w}/{r}']=dict(held=x==2 or w%2==1,values=values,mean=mean,spread=max(values)-min(values),
     proxy=proxy,local=local,axial=axial[i],three=axial[i]+dx+dy,dx=dx,dy=dy)
 metrics={}
 for label in ('all','held'):
  rows=[v for v in data.values() if label=='all' or v['held']]
  stats={}
  for k in ('proxy','local','axial','three'):
   errors=[v[k]-v['mean'] for v in rows]
   rel=[abs(v[k]/v['mean']-1) for v in rows if abs(v['mean'])>1.e-7]
   stats[k]=dict(rms=sqrt(fsum(x*x for x in errors)/len(errors)),peak=max(map(abs,errors)),relative=max(rel),count=sum(x<.05 for x in rel),total=len(rel))
  metrics[label]=stats
 print(key,vac,metrics['held'])
 Path(key+'.json').write_text(json.dumps(dict(vacuum=vac,metrics=metrics,data=data),indent=1))
if __name__=='__main__':
 for key in sys.argv[1:] or cases:run(key)
