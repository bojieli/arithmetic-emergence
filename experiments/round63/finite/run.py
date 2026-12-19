from math import comb,pi,sqrt
from cmath import exp,phase
from pathlib import Path
import json
def filter_weights(k,method):
 j=range(-4,5)
 if not method:return [exp(-2j*pi*k*x/5)/5 if abs(x)<=2 else 0 for x in j]
 w=[comb(8,x+4)/256 for x in j]
 f=[exp(-2j*pi*k*x/5) for x in j]
 for basis in [[1]*9,list(j),[x*x-2 for x in j]]:
  scale=sum(a*b*c for a,b,c in zip(f,w,basis))/sum(b*c*c for b,c in zip(w,basis))
  f=[a-scale*c for a,c in zip(f,basis)]
 return [a*b for a,b in zip(f,w)]
out={}
for row in Path('samples.txt').read_text().splitlines():
 s=row.split()
 blank,a,b,k,t=map(int,s[:5]);v=list(map(float,s[5:]))
 assert len(v)%9==0
 for freq in ([k] if k else [1,2]):
  for method in [0,1]:
   w=filter_weights(freq,method)
   Z=sum(sum(x*y for x,y in zip(w,v[i:i+9]))**2 for i in range(0,len(v),9))
   pred=3*round(phase(Z)*5/(2*pi))%5 if abs(Z)>1e-24 else None
   key=str((blank,a<0,freq,method))
   out.setdefault(key,[]).append(dict(a=a,b=b,t=t,mag=sqrt(abs(Z)),pred=pred,ok=a>=0 and pred==a*b%5))
for key,rows in out.items():
 assert len(rows)==(45 if rows[0]['a']<0 else 225)
 print(key,sum(r['ok'] for r in rows),sum(r['ok'] and r['a']*r['b']>0 for r in rows), 'median %.4g'%sorted(r['mag'] for r in rows)[len(rows)//2])
Path('results.json').write_text(json.dumps(out,indent=1))
