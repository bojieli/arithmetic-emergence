from acquire import *
import math,cmath
from functools import cache
from collections import Counter
tau=math.tau;delta=tau/5
@cache
def roots(n):return [cmath.exp(-1j*tau*j/n) for j in range(n)]
def fourier(v,k):
 if k==1:return sum(x*y for x,y in zip(v,roots(len(v))))
 return sum(math.fsum(v[i::5])*roots(5)[(i*(k//(len(v)//5)))%5] for i in range(5))
def observe(v,d):
 m=v[1::2];u=v[::2];f=len(u)//5
 s=math.fsum(m)
 return dict(z=fourier(u,f)*.01/d,r=fourier(u,2*f)*.01/d,intensity=fourier(m,f)/s if s else 0j,center=fourier(m,1)/s if s else 0j,mass=s*.2/d)
def classify(w,t=1e-12,factor=2):
 if abs(w)<=t:return None
 return round(cmath.phase(w*w)/delta)*pow(factor,-1,5)%5
def decide(o,init,f,kind='z',t=1e-12):
 w=o[kind]
 eligible=kind!='intensity' or o['mass']>=1e-6
 raw=classify(w,t) if eligible else None
 pil,cent,mem=None,None,None
 if raw!=None:
  u=w/abs(w)
  if abs(o['r'])>1e-9:pil=classify(u*u*o['r'].conjugate(),0,4)
  def by(obs):
   y=obs['center']
   if abs(y)>.1 and obs['mass']>=1e-6:return classify(u*(y.conjugate()/abs(y))**f,0)
  cent=by(o);mem=by(init)
 return [raw,pil,cent,mem]
def load():
 x=array('d',Path('profiles.bin').read_bytes())
 if sys.byteorder!='little':x.byteswap()
 ix=0;out=[];saved={};shiftdelta=[];residual=[]
 for job in jobs():
  tag,d,q,a,b,spin,law,g,L,ca,amp,pil,ps,bs,ox,mode=job
  target=q*a*b%5 if min(a,b)>=0 and g else None
  n=d*5*L
  for j,t in enumerate([0,2.4,4.8,6.4]):
   peak=x[ix];v=x[ix+1:ix+2*n+1];ix+=2*n+1
   o=observe(v,d)
   if j==0:init=o;v0=v
   if tag=='pilot':saved[(a,b,j)]=v
   if tag=='shift':
    w=saved[a,b,j]
    shiftdelta.append(max(abs(v[i]-w[(i-2*ox)%(2*n)]) for i in range(2*n)))
   dec=decide(o,init,n//5);strict=decide(o,init,n//5,t=1e-10);clock=decide(o,init,n//5,'intensity')
   views=[]
   if j==3:
    for off in range(5):
     r=observe(v[2*off:]+v[:2*off],d);ri=observe(v0[2*off:]+v0[:2*off],d)
     views.append([decide(r,ri,n//5),decide(r,ri,n//5,'intensity')])
     residual.append(abs(r['center']-o['center']*cmath.exp(1j*tau*off/n)))
   out.append(dict(tag=tag,d=d,q=q,a=a,b=b,t=t,target=target,peak=peak,stats=o,dec=dec,strict=strict,clock=clock,views=views))
 assert len(x)==ix
 print('physical shift',max(shiftdelta),'center error',max(residual))
 return out
def report(rows):
 print('peak',max(r['peak'] for r in rows))
 for tag in dict.fromkeys(r['tag'] for r in rows):
  v=[r for r in rows if r['t']==6.4 and r['tag']==tag]
  live=[r for r in v if r['target']!=None];null=[r for r in v if r['target']==None]
  print(tag,'live',len(live),'null',len(null),'min Z,R,I,L',*[min(abs(r['stats'][k]) for r in live or null) for k in ('z','r','intensity','center')])
  for field in ['dec','strict','clock']:
   print(field,*[Counter(None if r[field][i]==None else (r[field][i]-r['target'])%5 for r in live) for i in range(4)],'false',*[sum(r[field][i]!=None for r in null) for i in range(4)])
  print('inconsistent',*[sum(view[chan][i]!=r[key][i] for r in v for view in r['views']) for chan,key in enumerate(['dec','clock']) for i in [1,2,3]])
if __name__=='__main__':
 rows=load();report(rows)
 Path('results.json').write_text(json.dumps(rows,default=lambda z:[z.real,z.imag],allow_nan=False,separators=(',',':'))+'\n')
