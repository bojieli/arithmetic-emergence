from acquire import *
from math import pi,fsum
import cmath
from collections import Counter
delta=2*pi/5
phase=[cmath.exp(-1j*delta*i) for i in range(5)]
def coeff(v,k,l):
 return sum(x*phase[(k*(i//5)+l*(i%5))%5] for i,x in enumerate(v))/25
def measure(v):
 return tuple(coeff(v,k,l) for k,l in [(1,0),(1,1),(0,2)])
def decode(z,threshold=1e-12,old=False):
 x,y,r=z
 if min(abs(x),abs(y),1 if old else abs(r))<=threshold:return None
 d=y*x.conjugate()
 h=d if old else d*d*r.conjugate()
 return round(2*cmath.phase(h)/delta)*pow(4 if old else 8,-1,5)%5
def shift(v,ox,ow):
 return [v[5*((x-ox)%5)+(w-ow)%5] for x in range(5) for w in range(5)]
def analyze():
 raw=array('d',Path('profiles.bin').read_bytes())
 if sys.byteorder!='little':raw.byteswap()
 out=[];ix=0;ref={}
 for (big,q),jobs in cases():
  for a,b,d,g,p,ph,ox,ow,t in jobs:
   target=None if min(a,b)<0 or not g else q*a*b%5
   group='off' if g==0 else 'absent' if p==0 else 'mismatch' if ph else 'shift' if ox else 'sweep' if p!=.001 else 'main'
   for T in (.2,.4,.8,1.6,3.2):
    peak=raw[ix]
    v=raw[ix+1:ix+26];ix+=26
    z=measure(v)
    x,y,r=z
    e=None if target==None else cmath.phase((y*x.conjugate())**4*(r.conjugate())**2*cmath.exp(-8j*target*delta))
    row=dict(group=group,q=q,a=a,b=b,d=d,g=g,p=p,ph=ph,ox=ox,ow=ow,T=T,peak=peak,target=target,x=x,y=y,r=r,error=e,low=decode(z),high=decode(z,1e-10),old=decode(z,old=True))
    key=(a,b,d,T)
    if group=='main' and q==1:ref[key]=v
    if group=='shift':row['difference']=max(abs(x-y) for x,y in zip(v,shift(ref[key],ox,ow)))
    if T==.8 and group=='main':
     shifted=[measure(shift(v,i,j)) for i in range(5) for j in range(5)]
     row['inconsistent']=sum(decode(s)!=decode(z) for s in shifted)
     row['inconsistenthigh']=sum(decode(s,1e-10)!=decode(z,1e-10) for s in shifted)
     row['oldok']=sum(decode(s,old=True)==target for s in shifted)
    out.append(row)
 assert ix==len(raw)
 return out
def report(rows):
 print('peak',max(r['peak'] for r in rows),'n',len(rows)//5)
 def describe(name,v):
  live=[r for r in v if r['target']!=None]
  omit=[r for r in v if r['target']==None]
  print(name,len(live),'low/high',*[Counter(None if r[k]==None else (r[k]-r['target'])%5 for r in live) for k in ['low','high']], 'omitted',len(omit),sum(r['low']!=None for r in omit),'peak omitted Y',max([abs(r['y']) for r in omit] or [0]))
  if live:print('min X Y R',*[min(abs(r[k]) for r in live) for k in ['x','y','r']],'max angular err',max(abs(r['error']) for r in live))
 for q in [1,-1,0]:
  for T in [.2,.4,.8,1.6,3.2]:
   v=[r for r in rows if r['group']=='main' and r['T']==T and r['q']==q]
   describe((q,T),v)
   if T==.8:print('inconsistent low high, prior active hits',*[sum(r[k] for r in v if r['target']!=None) for k in ['inconsistent','inconsistenthigh','oldok']], 'omission inconsistent',sum(r['inconsistent'] for r in v if r['target']==None))
 for label in ['off','absent','mismatch','shift']:
  v=[r for r in rows if r['group']==label and r['T']==.8]
  describe(label,v)
  if label=='shift':print('max physical discrepancy',max(r['difference'] for r in v))
 for p in [.00001,.0001,.001,.01,.1]:
  v=[r for r in rows if r['group'] in ['main','sweep'] and r['p']==p and r['q']==1 and r['d']==8 and r['T']==.8]
  describe(p,v)
if __name__=='__main__':
 rows=analyze()
 report(rows)
 Path('results.json').write_text(json.dumps(rows,default=lambda z:[z.real,z.imag],allow_nan=False,separators=(',',':'))+'\n')
