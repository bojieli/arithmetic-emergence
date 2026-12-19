from acquire import *
from collections import Counter
import math,cmath
delta=math.tau/5
e=2/(2+.04*(.2*math.log(84.79318771573914)-.8));f=2-e
c2=(1+.20890894205034952)*.5*(e*e+f*f)*(.5/e+.5/f)**2
h=.05
def harmonic(v,k):
 mu=sum(v)/len(v)
 return (2/len(v))*sum((x-mu)*cmath.exp(1j*k*math.tau*i/len(v)) for i,x in enumerate(v))
def dec(z,factor):
 return round(cmath.phase(z*z)/delta)*pow(factor,-1,5)%5
def ar(v):
 u=harmonic(v,1);r=harmonic(v,2)
 return u,r,dec(u*u*r.conjugate(),4) if abs(u)>1e-10 and abs(r)>1e-9 else None
def assess(raw,panels):
 out=[];ix=0
 for (L,q),jobs in panels:
  for tag,a,b,k,g,mu,n,amp,mis in jobs:
   samples=[]
   for j in range(4):
    samples.append([raw[ix+6*i:ix+6*i+6] for i in range(L)]);ix+=6*L
   meanE=[sum(sum(v[:3]) for v in s)/L for s in samples]
   pressure=[v[0]+v[1]-v[2] for v in samples[2]]
   y,r,full=ar(pressure)
   target=None if min(a,b)<0 or not g else q*a*b%5
   loc=[];refs=[];energy=[]
   for i in range(L):
    e0,ec,e1=[sum(s[i][:3]) for s in samples[1:]]
    ref=complex(*samples[2][i][4:6])
    u=(-(e1-2*ec+e0)/(h*h)-1j*(samples[3][i][3]-samples[1][i][3])/(2*h))/c2
    z=u*ref
    active=abs(u)>1e-10 and abs(ref)>.001
    loc.append([abs(u),abs(ref),dec(z,2) if active else None,dec(u,2) if abs(u)>1e-10 else None,dec(z*cmath.exp(1j*delta),2) if active else None,
      abs(cmath.phase(z*z*cmath.exp(-2j*delta*target))) if active and target!=None else None])
    v=pressure[i:]+pressure[:i]
    refs.append([ar(v)[2],ar(v[::L//10])[2]])
   out.append(dict(L=L,q=q,tag=tag,a=a,b=b,wind=k,mis=mis,amp=amp,g=g,target=target,energy=max(abs(x-meanE[0]) for x in meanE),y=y,r=r,full=full,
     err=abs(cmath.phase((y*y*r.conjugate())**2*cmath.exp(-4j*delta*target))) if target!=None else None,
     loc=loc,views=refs))
 assert ix==len(raw)
 return out
def report(rows):
 print('energy drift',max(r['energy'] for r in rows))
 for L,q,tag,amp in sorted(set((r['L'],r['q'],r['tag'],r['amp']) for r in rows)):
  group=[r for r in rows if (r['L'],r['q'],r['tag'],r['amp'])==(L,q,tag,amp)]
  live=[r for r in group if r['target']!=None]
  null=[r for r in group if r['target']==None]
  print(L,q,tag,amp,len(live),len(null))
  def hist(v):return Counter(None if y==None else (y-x)%5 for x,y in v)
  print('one',*[hist((r['target'],v[i]) for r in live for v in r['loc']) for i in [2,3,4]],'badnull',sum(v[2]!=None for r in null for v in r['loc']),'maxerr',max([v[5] or 0 for r in live for v in r['loc']] or [0]))
  print('array',hist((r['target'],r['full']) for r in live),*[hist((r['target'],v[i]) for r in live for v in r['views']) for i in [0,1]],'badnull',sum(v[1]!=None for r in null for v in r['views']),'maxerr',max([r['err'] for r in live] or [0]))
  if live:print('min Y R J U',*[min(abs(r[k]) for r in live) for k in ['y','r']],*[min(v[k] for r in live for v in r['loc']) for k in [0,1]])
if __name__=='__main__':
 raw=array('d',Path('records.bin').read_bytes())
 if sys.byteorder!='little':raw.byteswap()
 rows=assess(raw,groups());report(rows)
 Path('results.json').write_text(json.dumps(rows,default=lambda z:[z.real,z.imag],separators=(',',':'),allow_nan=False)+'\n')
