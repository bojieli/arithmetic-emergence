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
 return [sum(a*b for a,b in zip(v,weights(n,k)))/((1-cmath.exp(2j*pi*k/4))*(1-cmath.exp(2j*pi*k/5)) if p!=5 else 1) for k in ((1,2) if p==5 else (1,9,3,13))]
def forecast(p,n,q,d,a,b,e,t,eps,full,g):
 K=.20890894205034952*eps**2
 H=1+.20890894205034952-K
 def wave(k):return 4*K*sin(pi*k/n)**2+4*H*sin(5*pi*k/n)**2
 def D(k):return 2+T*(.2*log(84.79318771573914)-.8-wave(k))
 nu=sum(2*K*(1-cos(2*pi*b*q*r/p))+2*H*(1-cos(10*pi*b*q*r/p)) for r in [0,5,10])
 return [(10/p)*T*g*e**2/eps*(1-wave(k)/C)*H**2*(T*T*(wave(4)+wave(5)-wave(k)+12*(K+H)+2*nu)-2*T*(D(4)+D(5)))*cmath.exp(2j*pi*d*q*a*b/p) for k in [1,9]]
def score(z,old=False):
 for i,v in enumerate(z):
  x,y=v[2:] if old else v[:2]
  if min(abs(x),abs(y))<=1e-10:continue
  phi=2*(13*cmath.phase(x)-3*cmath.phase(y)) if old else 2*(9*cmath.phase(x)-cmath.phase(y))
  return i,round(phi*9/(2*pi))*pow(-320 if old else 160,-1,9)%9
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
   target=None if min(a,b)<0 or not gamma else q*a*b%p
   err=None;pred=None
   if p==9 and target!=None and b:
    pred=forecast(*g,*j);err=max(abs(x/y-1) for x,y in zip(z[2][:2],pred))
   rows.append(dict(p=p,q=q,a=a,b=b,e=e,eps=eps,full=full,gamma=gamma,peak=peak,z=z,pred=pred,error=err,target=target,
                    new=score(z) if p==9 else None,old=score(z,True) if p==9 else None))
 assert ix==len(raw)
 return rows
def report(rows):
 print('peak',max(max(r['peak']) for r in rows),'n',len(rows))
 for p in (9,5):
  pool=[r for r in rows if r['p']==p]
  print(p,'old max',max(abs(x) for r in pool for v in r['z'] for x in v[-2:]))
  for kind,pred in [('omit',lambda r:min(r['a'],r['b'])<0),('off',lambda r:not r['gamma'])]:
   cases=[r for r in pool if pred(r)]
   print(p,kind,len(cases),max(abs(x) for r in cases for v in r['z'] for x in v))
  if p==5:continue
  for q in [1,-1,0]:
   for full in [0,1]:
    for eps in (1,.125,.03125):
     active=[r for r in pool if r['q']==q and r['full']==full and r['eps']==eps and r['target']!=None and r['e']==.1]
     for nz in [True,False]:
      subset=[r for r in active if bool(r['b'])==nz]
      print(q,full,eps,int(nz),Counter((r['new'][0],r['new'][1]==r['target']) for r in subset),'err',max(r['error'] or 0 for r in subset),'t1',*[f'{abs(x):.4g}' for x in subset[0]['z'][1][:2]],'t2',*[f'{abs(x):.4g}' for x in subset[0]['z'][2][:2]])
  for eps in (1,.125,.03125):
   for r in pool:
    if r['a']==r['b']==r['q']==r['full']==1 and r['eps']==eps and r['gamma']:
     print('scale',eps,r['e'],r['error'],*[abs(x) for x in r['z'][2][:2]])
if __name__=='__main__':
 rows=analyze()
 report(rows)
 Path('results.json').write_text(json.dumps(rows,default=lambda z:[z.real,z.imag],allow_nan=False,separators=(',',':'))+'\n')
