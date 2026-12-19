from acquire import *
from math import pi,log,sin,cos
import cmath
from functools import cache
K=.20890894205034952
C=12*(1+K)
G=.001;T=.04
def coeff(p,n):
 return (1,2) if p==5 else (3,13)
@cache
def weights(n,k):
 return [2*cmath.exp(-2j*pi*k*t/n)/n for t in range(n)]
def harmonic(v,p,n,difference):
 return [sum(a*b for a,b in zip(v,weights(n,k)))/((1-cmath.exp(2j*pi*k/4))*(1-cmath.exp(2j*pi*k/5)) if difference and p!=5 else 1) for k in coeff(p,n)]
def classify(g,z,multi):
 p,n,q,d=g
 t=next((i for i,v in enumerate(z) if min(map(abs,v))>1e-10),None)
 if t is None:return None,None
 a,b=z[t]
 phi=cmath.phase(-a*a*b.conjugate()) if p==5 else multi*(13*cmath.phase(-a)-3*cmath.phase(-b))
 factor=3 if p==5 else pow(-32*multi,-1,p)
 if d==10 and p!=15:factor*=pow(5,-1,p)
 return t,(round(phi*p/(2*pi))*factor)%p
def analyze():
 raw=array('d',Path('profiles.bin').read_bytes())
 if sys.byteorder!='little':raw.byteswap()
 ix=0;rows=[]
 for g,jobs in allcases():
  p,n,q,d=g
  comparisons={}
  for a,b,e,t,eps in jobs:
   v=raw[ix:ix+n*(t+1)]
   if p==15:
    ref=comparisons.setdefault(b,v)
    print('p15',a,b,'max profile difference',max(abs(x-y) for x,y in zip(v,ref)))
   z=[harmonic(v[u*n:(u+1)*n],p,n,True) for u in range(t+1)]
   ix+=n*(t+1)
   target=None if min(a,b)<0 else q*a*b*(5 if p==15 else 1)%p
   rows.append(dict(g=g,a=a,b=b,e=e,t=t,eps=eps,target=target,z=z,o=classify(g,z,1),d=classify(g,z,2)))
 assert ix==len(raw)
 return rows
def report(rows):
 for g,jobs in allcases():
  for eps in sorted({j[-1] for j in jobs},reverse=True):
   cases=[r for r in rows if r['eps']==eps and r['g']==g]
   active=[r for r in cases if r['target'] is not None]
   omit=[r for r in cases if r['target'] is None]
   def score(c,k,lim):
    vals=[r for r in c if (r[k][0] if r[k][0]!=None else 99)<=lim]
    return len(c),len(vals),sum(r[k][1]==r['target'] for r in vals)
   print(g,eps,'act,reads,ordinary',score(active,'o',2),'double',score(active,'d',2),'omit',score(omit,'o',16),'early',score(cases,'o',1))
   for r in active:
    if r['a']==1 and r['b'] in (0,1,2):
     print(' b',r['b'],*[f'{abs(x):.4g}' for x in r['z'][2]],r['o'],r['d'],r['target'])
if __name__=='__main__':
 rows=analyze()
 report(rows)
 Path('results.json').write_text(json.dumps(rows,default=lambda z:[z.real,z.imag],allow_nan=False,separators=(',',':'))+'\n')
