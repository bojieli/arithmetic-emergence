from point_acquire import *
import math,cmath
from collections import Counter
e=2/(2+.04*(.2*math.log(84.79318771573914)-.8))
f=2-e
c2=(1+.20890894205034952)*.5*(e*e+f*f)*(.5/e+.5/f)**2
def harmonic(v):
 n=len(v);mu=sum(v)/n
 return (2/n)*sum((x-mu)*cmath.exp(1j*math.tau*i/n) for i,x in enumerate(v))
def decode(z,t=1e-12):return round(cmath.phase(z*z)*5/math.tau)*3%5 if abs(z)>t else None
def score():
 raw=array('d',Path('point.bin').read_bytes())
 if sys.byteorder!='little':raw.byteswap()
 ix=0;out=[]
 for (L,q),jobs in pointgroups():
  for a,b,k,g,mu,n in jobs:
   Es=[];Fs=[]
   for j in range(5):
    v=raw[ix:ix+4*L];ix+=4*L
    Es.append(sum(v[:3]));Fs.append(v[3])
    if j==2:
     z=harmonic([v[i]+v[i+1]-v[i+2] for i in range(0,len(v),4)])
   for h,off in [(.0125,1),(.05,2)]:
    u=-(Es[2+off]-2*Es[2]+Es[2-off])/(h*h*c2)-1j*(Fs[2+off]-Fs[2-off])/(2*h*c2)
    out.append(dict(a=a,b=b,g=g,L=L,q=q,mu=mu,h=h,z=z,u=u,goal=None if min(a,b)<0 or not g else q*a*b%5))
 assert ix==len(raw)
 return out
def report(rows):
 for L,q in [(20,1),(40,1),(20,-1),(20,0)]:
  for mu in [.05,.005]:
   for h in [.0125,.05]:
    v=[r for r in rows if (r['L'],r['q'],r['mu'],r['h'])==(L,q,mu,h)]
    live=[r for r in v if r['goal']!=None];omit=[r for r in v if r['goal']==None]
    print(L,q,mu,h,*[Counter(None if decode(r['u'],t)==None else (decode(r['u'],t)-r['goal'])%5 for r in live) for t in [1e-12,1e-10]],'null',len(omit),*[sum(decode(r['u'],t)!=None for r in omit) for t in [1e-12,1e-10]],'max',max(abs(r['u']) for r in omit),'min',min(abs(r['u']) for r in live),'max diff',max(abs(r['u']-r['z']) for r in live))
if __name__=='__main__':
 r=score()
 report(r)
 Path('results.json').write_text(json.dumps(r,default=lambda z:[z.real,z.imag],allow_nan=False,separators=(',',':'))+'\n')
