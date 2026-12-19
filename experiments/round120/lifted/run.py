from acquire import *
from math import pi,log,sin,cos
import cmath
from functools import cache
from collections import Counter
C=12*(1+.20890894205034952)
T=.04
@cache
def weights(n,k):
 return [2*cmath.exp(-2j*pi*k*t/n)/n for t in range(n)]
def harmonic(v,p,n):
 return [sum(a*b for a,b in zip(v,weights(n,k)))/((1-cmath.exp(2j*pi*k/4))*(1-cmath.exp(2j*pi*k/5))) for k in (1,9)]
def forecast(p,n,q,d,a,b,e,t,eps,full,g):
 K=.20890894205034952*eps**2
 H=1+.20890894205034952-K
 def wave(k):return 4*K*sin(pi*k/n)**2+4*H*sin(5*pi*k/n)**2
 def D(k):return 2+T*(.2*log(84.79318771573914)-.8-wave(k))
 nu=sum(2*K*(1-cos(2*pi*b*q*r/p))+2*H*(1-cos(10*pi*b*q*r/p)) for r in [0,5,10])
 return [(10/p)*T*g*e**2/eps*(1-wave(k)/C)*H**2*(T*T*(wave(4)+wave(5)-wave(k)+12*(K+H)+2*nu)-2*T*(D(4)+D(5)))*cmath.exp(2j*pi*d*q*a*b/p) for k in [1,9]]
def score(z,p,d,threshold):
 m=5 if p==25 else p
 for i,(x,y) in enumerate(z):
  if min(abs(x),abs(y))<=threshold:continue
  phi=2*(9*cmath.phase(x)-cmath.phase(y))
  return i,round(phi*m/(2*pi))*pow(16*(d*m//p),-1,m)%m
 return None,None
def analyze():
 raw=array('d',Path('profiles.bin').read_bytes())
 if sys.byteorder!='little':raw.byteswap()
 ix=0;rows=[]
 for g,jobs in allcases():
  p,n,q,d=g
  for j in jobs:
   a,b,e,t,eps,full,gamma=j
   z=[];peak=[e]
   for tick in range(t+1):
    z.append(harmonic(raw[ix:ix+n],p,n));ix+=n
    if tick:peak.append(raw[ix]);ix+=1
   target=None if min(a,b)<0 or not gamma else q*a*b%(5 if p==25 else p)
   err=None;pred=None
   if p!=5 and target!=None and b:
    pred=forecast(*g,*j);err=max(abs(x/y-1) for x,y in zip(z[2],pred))
   rows.append(dict(p=p,q=q,a=a,b=b,e=e,eps=eps,full=full,gamma=gamma,peak=peak,z=z,pred=pred,error=err,target=target,
                    scaled=score(z,p,d,eps*1e-10),fixed=score(z,p,d,1e-10)))
 assert ix==len(raw)
 return rows
def report(rows):
 print('max peak',max(max(r['peak']) for r in rows))
 for p in (25,5,9):
  pool=[r for r in rows if r['p']==p]
  for omit in (True,False):
   controls=[r for r in pool if r['target']==None and bool(r['gamma'])==omit]
   print(p,'omit' if omit else 'off',len(controls),max(abs(z)/r['eps'] for r in controls for v in r['z'] for z in v))
  for q,eps,f in sorted({(r['q'],r['eps'],r['full']) for r in pool}):
   cases=[r for r in pool if (r['q'],r['eps'],r['full'])==(q,eps,f) and r['target']!=None]
   print(p,q,eps,f,'scaled then fixed',*[Counter((r[k][0],r[k][1]==r['target']) for r in cases) for k in ['scaled','fixed']], 'min charged/eps',min(abs(z)/r['eps'] for r in cases if r['b'] for z in r['z'][2]),'maxerr',max(r['error'] or 0 for r in cases))
if __name__=='__main__':
 rows=analyze()
 report(rows)
 Path('results.json').write_text(json.dumps(rows,default=lambda z:[z.real,z.imag],allow_nan=False,separators=(',',':'))+'\n')
