from acquire import *
from math import pi
import cmath
from collections import Counter
def coeff(v,k,l):
 return sum(x*cmath.exp(-2j*pi*((k*(i//5)+l*(i%5))%5)/5) for i,x in enumerate(v))/25
def decoded(x,y,threshold):
 if min(abs(x),abs(y))<=threshold:return None
 return round(cmath.phase(y*x.conjugate())*5/pi)*pow(4,-1,5)%5
def analyze():
 raw=array('d',Path('profiles.bin').read_bytes())
 if sys.byteorder!='little':raw.byteswap()
 out=[];ix=0
 for (big,q),jobs in cases():
  for a,b,d,g,N,c,t,check in jobs:
   target=None if min(a,b)<0 or not g else q*a*b%5
   for T in (.2,.4,.8,1.6):
    peak=raw[ix]
    v=raw[ix+1:ix+26];ix+=26
    x,y=coeff(v,1,0),coeff(v,1,1)
    e=None if target==None else abs(cmath.phase((y*x.conjugate())**2*cmath.exp(-8j*pi*target/5)))
    out.append(dict(q=q,a=a,b=b,d=d,N=N,L=N/d,c=c,g=g,T=T,peak=peak,target=target,x=x,y=y,mean=sum(v)/25,phase_error=e,
       low=decoded(x,y,1e-12),high=decoded(x,y,1e-10),plow=decoded(x,y,d*1e-12),phigh=decoded(x,y,d*1e-10)))
 assert ix==len(raw)
 return out
def report(rows):
 print('peak',max(r['peak'] for r in rows))
 def score(v):
  return [sum(r[k]==r['target'] for r in v) for k in ['low','high','plow','phigh']]
 for T in [.2,.4,.8,1.6]:
  main=[r for r in rows if r['T']==T]
  for q in [1,-1,0]:
   for c in [0,1,CSTAR]:
    v=[r for r in main if r['q']==q and r['target']!=None and r['c']==c]
    print(T,q,c,len(v),score(v),'wrong',sum(r['low']!=None and r['low']!=r['target'] for r in v),'minimum',min(abs(r['y']) for r in v),'phase',max([r['phase_error'] for r in v if r['low']!=None] or [0]))
  omit=[r for r in main if r['target']==None]
  print('omit',len(omit),sum(r['low']!=None for r in omit),max(abs(r['y']) for r in omit))
 main=[r for r in rows if r['T']==.8 and r['q']==1 and r['target']!=None]
 for d,N in settings():
  v=[r for r in main if r['d']==d and r['N']==N]
  baseline={(r['a'],r['b']):r for r in v if not r['c']}
  for c in [0,1,CSTAR]:
   w=[r for r in v if r['c']==c]
   shift=max(abs(r['y']-baseline[r['a'],r['b']]['y']) for r in w)
   print('grid',d,N,c,score(w),'Y',min(abs(r['y']) for r in w),'shift',shift,'x0,y0,mean',*[w[0][k].real for k in ['x','y','mean']])
if __name__=='__main__':
 rows=analyze()
 report(rows)
 Path('results.json').write_text(json.dumps(rows,default=lambda z:[z.real,z.imag],allow_nan=False,separators=(',',':'))+'\n')
