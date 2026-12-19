from pathlib import Path
from math import pi,sin,cos,sqrt
from cmath import exp,phase
import json,hashlib,statistics
def load(path):
 d={}
 for line in Path(path).read_text().splitlines():
  f=line.split();key=tuple(map(int,f[:5]));v=list(map(float,f[5:]))
  assert len(v)%9==0 and key not in d
  d[key]=v
 return d
def analyze(v,offset):
 w=exp(-1j*offset*pi/4);vec=[]
 for j in range(0,len(v),9):
  x,y=[(v[j+4+i]-v[j+4-i])*.5 for i in (1,2)]
  z=.8*(x*sin(2*pi/5)+y*sin(4*pi/5)+1j*(x*sin(4*pi/5)+y*sin(8*pi/5)))
  vec.append(z)
 Q=sum((w*z)**2 for z in vec);c1=sum(z.real**2 for z in vec);c2=sum(z.imag**2 for z in vec)
 pred=3*round(5*phase(Q)/(2*pi))%5 if abs(Q)>1e-24 else None
 return dict(mag=sqrt(abs(Q)),pred=pred,power1=c1,power2=c2,re=Q.real,im=Q.imag,coherence=abs(Q)/(c1+c2) if c1+c2 else 0)
def panel(rule):
 d=load(f'{rule}.txt');ref=load('../../round70/localized/0.txt');assert len(d)==1728
 B={k:v for k,v in d.items() if k[1]<0 and k[2]>=0}
 diff=max(abs(x-y) for k,v in B.items() for x,y in zip(v,ref[k]))
 odd=max(abs(v[i]-v[i//9*9+8-i%9]) for v in B.values() for i in range(len(v)))
 assert max(diff,odd)<1e-7
 records=[]
 for (blank,a,b,h,t),v in d.items():
  r=analyze(v,h);valid=a>=0 and b>=0
  records.append(dict(blank=blank,a=a,b=b,offset=h,t=t//5,correct=valid and r['pred']==a*b%5,reverse=valid and r['pred']==(-a*b)%5,**r))
 sums=[]
 for blank in (0,1):
  for h in (0,-1,1):
   g=[r for r in records if r['blank']==blank and r['offset']==h and min(r['a'],r['b'])>=0]
   assert len(g)==225
   non=[r for r in g if r['a']*r['b']>0];assert len(non)==144
   u=[r for r in g if r['a']==0]
   q=dict(rule=rule,blank=blank,offset=h,correct=sum(x['correct'] for x in g),nonzero=sum(x['correct'] for x in non),reverse_nonzero=sum(x['reverse'] for x in non),invalid=sum(x['pred']==None for x in g),always=sum(all(x['correct'] for x in g if x['a']==a and x['b']==b) for a in range(5) for b in range(5)),median=statistics.median(x['mag'] for x in g),
      a0_rms=[sqrt(statistics.mean(x[k] for x in u)) for k in ('power1','power2')],product_rms=[[sqrt(statistics.mean(x[k] for x in g if x['a']*x['b']%5==prod)) for k in ('power1','power2')] for prod in range(5)],by_time=[sum(x['correct'] for x in g if x['t']==t) for t in range(36,61,3)])
   print(rule,blank,h,*[q[k] for k in ('correct','nonzero','reverse_nonzero','invalid','always','median','a0_rms')]);sums.append(q)
 solos={}
 for side in ('A','B','none'):
  selected=[x for x in records if (x['a']>=0,x['b']>=0)==(side=='A',side=='B')]
  solos[side]=dict(count=len(selected),maximum=max(x['mag'] for x in selected),valid=sum(x['pred']!=None for x in selected))
 print(diff,odd,solos)
 return dict(rule=rule,reference=diff,odd=odd,solo=solos,summary=sums,records=records)
if __name__=='__main__':
 out=[panel(i) for i in (0,1) if Path(f'{i}.txt').exists()]
 if len(out)==2:
  Path('results.json').write_text(json.dumps(dict(sha256={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in Path('.').glob('?.txt')},panels=out),indent=1,allow_nan=False)+'\n')
