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
def classify(p,z):
 ti=next((i for i in range(3) if min(map(abs,z[i]))>1e-10),None)
 if ti==None:return None,None
 a,b=z[ti]
 phi=cmath.phase(-a*a*b.conjugate()) if p==5 else 13*cmath.phase(-a)-3*cmath.phase(-b)
 factor=3 if p==5 else pow(-32,-1,p)
 return ti,(round(phi*p/(2*pi))*factor)%p
def wave(n,k):
 return 4*K*sin(pi*k/n)**2+4*sin(5*pi*k/n)**2
def analytic(p,n,e):
 U=84.79318771573914
 d=2+T*(.2*log(U)-.8-4*(1+K)-wave(n,4))
 D=(4*(1+K)+K)*d-4*T*(K*K+1)-4*(1+K)*T*K
 predicted=[]
 for k,j in ((3,1),(13,9)):
  B=2*D+(wave(n,4)+wave(n,j)-wave(n,k))*(d-T*K)
  val=20*T*G*(1-wave(n,k)/C)*T*G*K*K/C/4*B-9.41346282988247e-12
  predicted.append(val*e**3*(p-1)/p**2)
 return predicted
def analyze():
 raw=array('d',Path('profiles.bin').read_bytes())
 if sys.byteorder!='little':raw.byteswap()
 ix=0;rows=[];stability=[]
 for group,((p,n,q),jobs) in enumerate(allcases()):
  for a,b,e,t in jobs:
   if t>2:
    for sat in (0,1):
     series=raw[ix:ix+t];ix+=t
     stability.append(dict(p=p,n=n,q=q,a=a,b=b,e=e,sat=sat,series=list(series),
          cross=next((i+1 for i,x in enumerate(series) if x>1e4),None),stop=next((i+1 for i,x in enumerate(series) if x>1e12),None),peak=max(series)))
    continue
   v=[]
   for sat in [0,1]:
    z=[harmonic(raw[ix+u*n:ix+(u+1)*n],p,n,u!=3) for u in range(4)]
    ix+=4*n
    ti,read=classify(p,z)
    v.append(dict(z=z[:3],read=read,tick=ti))
    if sat==0:prediction=[T*G*(1-wave(n,k)/C)*x for x,k in zip(z[3],coeff(p,n))]
   shift=[x-y for x,y in zip(v[1]['z'][2],v[0]['z'][2])]
   error=[abs(x-y) for x,y in zip(shift,prediction)]
   target=(q*a*b)%p if min(a,b)>=0 else None
   rows.append(dict(group=group,p=p,n=n,a=a,b=b,q=q,e=e,target=target,v=v,shift=shift,pred=prediction,error=error))
 assert ix==len(raw)
 return rows,stability
def report(rows,stability):
 for group in range(8):
  tests=[r for r in rows if r['group']==group]
  if group>5:
   for t in tests:print('scaling',group,t['e'],*[abs(v) for v in t['pred']])
   continue
  for amp in sorted({r['e'] for r in tests}):
   keep=[r for r in tests if r['e']==amp]
   valid=[r for r in keep if r['target']!=None]
   omit=[r for r in keep if r['target']==None]
   charged=[r for r in valid if r['p']==5 or r['b']!=0]
   zero=[r for r in valid if r['p']!=5 and r['b']==0]
   def score(rs,s):
    return sum(r['v'][s]['read']==r['target'] and r['v'][s]['tick']==2 for r in rs)
   print(group,amp,'charged',len(charged),*[score(charged,i) for i in range(2)],'zero',len(zero),*[score(zero,i) for i in range(2)],'controls',len(omit),
    *[sum(r['v'][i]['read']!=None for r in omit) for i in range(2)],'shift',max(abs(v) for r in charged for v in r['shift']),'err',max(v for r in charged for v in r['error']))
   if zero:
    z=zero[0]
    print('b0',amp,[[round(x.real*1e10,5) for x in u['z'][2]] for u in z['v']])
    if amp>0:
     approx=analytic(z['p'],z['n'],amp)
     print('weak relative discrepancy',*[max(abs(x/y-1) for x,y in zip(u['z'][2],approx)) for u in z['v']])
 for s in stability:print('peaks',s['p'],s['b'],s['e'],s['sat'],s['cross'],s['stop'],s['peak'])
if __name__=='__main__':
 r,s=analyze()
 report(r,s)
 Path('results.json').write_text(json.dumps(dict(rows=r,stability=s),default=lambda z:[z.real,z.imag],allow_nan=False,separators=(',',':'))+'\n')

