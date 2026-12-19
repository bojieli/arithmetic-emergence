from collections import defaultdict
from cmath import exp,phase
from math import tau
import sys,json
from pathlib import Path
data=defaultdict(lambda:[0j]*32)
for line in sys.stdin:
 w=line.split();m,q,a,b,j=map(int,w[:5])
 v=data[m,q,a,b]
 for k,y in enumerate(w[5:-1]):v[k]+=float(y)*exp(-1j*tau*j/m)/m
out=[]
for (m,q,a,b),y in data.items():
 x=data[m,q,a,0]
 i=max(range(len(x)),key=lambda k:abs(x[k]))
 row=dict(m=m,q=q,a=a,b=b,i=i+1,amp=abs(x[i]),peak=max(map(abs,y)))
 if abs(x[i])>=1e-11 and q:
  z=y[i]/x[i]
  row.update(decoded=round(m*phase(z)/tau)%m,expected=(a*b*pow(q,-1,m))%m,error=abs(z-exp(1j*tau*a*b*pow(q,-1,m)/m)))
 out.append(row)
for m in [5,7,9,11]:
 z=[x for x in out if x['m']==m and x['q'] and x['b']]
 t=[x for x in z if 'decoded'in x]
 print(m,len(z),len(t),min(x['amp']for x in z),max(x['error']for x in t),sum(x['decoded']==x['expected']for x in t),max(x['i']for x in t))
print('null',max(x['peak']for x in out if not x['q']))
Path('cycle.json').write_text(json.dumps(out))
