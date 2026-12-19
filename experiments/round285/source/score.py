from math import gcd,tau
from cmath import exp
from collections import defaultdict
from pathlib import Path
import json,sys
data=defaultdict(dict)
peak=0.
for line in sys.stdin:
 s=line.split()
 m,q,b,n,L=map(int,s[:5]);g=float(s[5]);j=int(s[6])
 peak=max(peak,float(s[7]))
 v=list(map(float,s[8:]));assert len(v)==m
 data[m,q,n,L,g,b][j]=v
rows=[]
for (m,q,n,L,g,b),t in data.items():
 assert len(t)==64
 d=gcd(q,m);p=m//d
 for a in range(1,m):
  w=[exp(-1j*tau*a*x/m)/m for x in range(m)]
  def read(f):return [sum(z*y for z,y in zip(x,w))for x in f.values()]
  ref=read(data[m,q,n,L,g,0]);sig=read(t)
  if not g or not q or a%d:
   assert max(map(abs,sig))<1e-12
   continue
  if b%d:continue
  pred=exp(1j*tau*(a//d)*(b//d)*pow(q//d,-1,p)/p)
  i=max(range(len(ref)),key=lambda j:abs(ref[j]))
  amp=abs(ref[i])
  err=abs(sig[i]-pred*ref[i])
  rows.append(dict(m=m,q=q,n=n,L=L,a=a,b=b,d=d,amp=amp,t=i+1,first=abs(sig[0]),err=err,relative=err/max(amp,1e-30)))
print('traces',len(data),'peak',peak)
for m in sorted({x['m']for x in rows}):
 for L in sorted(set((m,5))):
  for n in [1,2,4]:
   v=[x for x in rows if (x['m'],x['L'],x['n'])==(m,L,n)]
   obs=[x for x in v if x['amp']>1e-8]
   print(m,L,n,len(v),len(obs),min(x['amp']for x in v),max(x['relative']for x in obs),max(x['err']for x in v))
Path('results.json').write_text(json.dumps(rows))
