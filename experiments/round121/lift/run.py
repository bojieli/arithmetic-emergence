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
  for a,b,d,g,old,t in jobs:
   target=None if min(a,b)<0 or not g else q*a*b%5
   for T in (.2,.4,.8,1.6,3.2):
    peak=raw[ix]
    v=raw[ix+1:ix+26];ix+=26
    x,y=coeff(v,1,0),coeff(v,1,1)
    out.append(dict(q=q,a=a,b=b,d=d,g=g,T=T,peak=peak,target=target,x=x,y=y,raw=coeff(v,0,1),low=decoded(x,y,1e-12),high=decoded(x,y,1e-10)))
 assert ix==len(raw)
 return out
def report(rows):
 print('peak',max(r['peak'] for r in rows))
 for q in (1,-1,0):
  for T in (.2,.4,.8,1.6,3.2):
   sample=[r for r in rows if r['T']==T and r['q']==q]
   active=[r for r in sample if r['target']!=None]
   omit=[r for r in sample if r['target']==None]
   print(q,T,len(active),*[Counter('silent' if r[k]==None else 'ok' if r[k]==r['target'] else 'miss' for r in active) for k in ['low','high']],len(omit),sum(r['low']!=None for r in omit))
 for d in [1,2,4,8,16,32,64,128]:
  a=[r for r in rows if r['T']==.8 and r['q']==1 and r['d']==d and r['target']!=None]
  print('d',d,'min x',min(abs(r['x']) for r in a),'y',*[format(abs(r['y']),'.8g') for r in a if r['a']==0])
 for label,cond in [('omitA',lambda r:r['a']==-1),('omitB',lambda r:r['b']==-1),('off',lambda r:r['g']==0)]:
  sample=[r for r in rows if cond(r)]
  print(label,'mixed peak',max(abs(r['y']) for r in sample),'ordinary peak',max(abs(r['raw']) for r in sample))
if __name__=='__main__':
 rows=analyze()
 report(rows)
 Path('results.json').write_text(json.dumps(rows,default=lambda z:[z.real,z.imag],allow_nan=False,separators=(',',':'))+'\n')
