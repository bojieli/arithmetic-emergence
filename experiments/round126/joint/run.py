from acquire import *
from math import pi
import cmath
from collections import Counter
def harmonic(x):return .4*sum(z*cmath.exp(-2j*pi*i/5) for i,z in enumerate(x))
def read(z,threshold=1e-12):
 if abs(z)<=threshold:return None
 return round(cmath.phase(z*z)*5/(2*pi))*3%5
def analyze():
 raw=array('d',Path('profiles.bin').read_bytes())
 if sys.byteorder!='little':raw.byteswap()
 ix=0;rows=[]
 for q,jobs in groups():
  for tag,a,b,d,g,amp,pr,spin,phase,bias,beta in jobs:
   for j in range(6):
    n,peak,theta,*v=raw[ix:ix+18];ix+=18
    neutral=harmonic(v[:5])
    clocks=[complex(s,t) for s,t in zip(v[5:10],v[10:15])]
    c=sum(clocks)/5
    angle=harmonic([cmath.phase(z*c.conjugate()) for z in clocks]) if pr else None
    intensity=harmonic([abs(z/c)**2 for z in clocks]) if pr else None
    target=None if min(a,b)<0 or not g else q*a*b%5
    rows.append(dict(q=q,tag=tag,a=a,b=b,d=d,g=g,amp=amp,probe=pr,spin=spin,phase=phase,bias=bias,beta=beta,n=n,j=j,t=n*.2/d,peak=peak,theta=theta,mean=sum(v[:5])/5,neutral=neutral,clock=c,angle=angle,intensity=intensity,target=target))
 assert ix==len(raw)
 def key(r,a,b):return (r['q'],r['tag'],a,b,r['d'],r['g'],r['probe'],r['j'],r['beta'])
 index={key(r,r['a'],r['b']):r for r in rows}
 assert len(index)==len(rows)
 for r in rows:
  if not r['probe']:continue
  a,b=r['a'],r['b']
  def c(x,y):return index[key(r,x,y)]['clock']
  r['delta']=cmath.phase(c(a,b)*c(-1,-1).conjugate())
  r['both']=cmath.phase(c(a,b)*c(-1,-1)*c(a,-1).conjugate()*c(-1,b).conjugate())
 return rows
def report(rows):
 print('peak',max(r['peak'] for r in rows))
 for label in ['neutral','angle','intensity']:
  for j in range(1,6):
   main=[r for r in rows if r['tag']=='main' and r['j']==j and r[label]!=None]
   for kind in ([True,False] if label=='neutral' else [True]):
    v=[r for r in main if bool(r['probe'])==kind and r['target']!=None]
    omit=[r for r in main if bool(r['probe'])==kind and r['target']==None]
    print(label,kind,j,len(v),Counter(None if read(r[label])==None else (read(r[label])-r['target'])%5 for r in v),'strict',sum(read(r[label],1e-10)==r['target'] for r in v),'minmax',min(abs(r[label]) for r in v),max(abs(r[label]) for r in v),'null',len(omit),max(abs(r[label]) for r in omit),sum(read(r[label])!=None for r in omit))
 for d in [1,8,32,64]:
  v=[r for r in rows if r['tag']=='main' and r['q']==1 and r['j']==4 and r['d']==d and r['probe'] and min(r['a'],r['b'])>=0]
  for g in [.001,0]:
   w=[r for r in v if r['g']==g]
   print(d,g,'delta',*[f'{r["delta"]:.5g}' for r in w if r['a']==0],'both',max(abs(r['both']) for r in w),'spread',max(abs(r['delta']-s['delta']) for r in w for s in w if r['b']==s['b']))
 for r in rows:
  if r['a']==r['b']==2 and r['probe'] and r['q']==1 and r['d']==8 and r['j']==4:
   print(r['tag'],r['g'],r['delta'],r['both'],abs(r['angle']),abs(r['intensity']),abs(r['neutral']))
 v=[r for r in rows if r['tag']=='bias' and r['j']==0]
 print('sextic check',v[1]['mean']-v[0]['mean'],-.04*.1**5/4096)
if __name__=='__main__':
 rows=analyze()
 report(rows)
 Path('results.json').write_text(json.dumps(rows,default=lambda z:[z.real,z.imag],allow_nan=False,separators=(',',':'))+'\n')
