from math import gcd,log
from itertools import combinations
from collections import defaultdict
import json
orders=[d for d in range(1,61) if 60%d==0]
Knum=20890894205034952
den=64*10**17
Jnum=den+63*Knum
r0=1+.04*(.2*log(84.79318771573914)-.8)
g=[1,r0,r0,1]
v={(0,0,0):1}
events={}
xy={r:[1] for r in orders}
for n in range(1,13):
 w=defaultdict(int)
 for (x,y,z),f in v.items():
  for s,c in [(1,Knum),(-1,Knum),(5,Jnum),(-5,Jnum)]:
   t=f*c
   w[(x+s)%60,y,z]+=t
   w[x,(y+s)%60,(z+s*x)%60]+=t
 v=w
 if n%2:continue
 q={o:sum(w.get((0,0,z),0) for z in range(0,60,o)) for o in orders}
 for r in orders:xy[r].extend([0,q[r]])
 for a,b in combinations(orders,2):
  if q[a]!=q[b] and (a,b) not in events:
   events[a,b]=(n,(q[a]-q[b])/((25*den)**n)/g[n%4])
rows=[[a,b,*events.get((a,b),(None,None))] for a,b in combinations(orders,2)]
print(json.dumps(rows))

# Compose W walks by the binomial theorem. Use exact moments before converting
# the temporal recurrence to 65 significant digits.
from decimal import Decimal as D,getcontext
from math import comb
getcontext().prec=65
r1=1+D('.04')*(D('.2')*D('84.79318771573914').ln()-D('.8'))
g=[1,r1,r1,1]
out=[]
for W in (40,60,80):
 w=[1]+[0]*(W-1)
 ww=[1]
 for t in range(12):
  w=[Knum*(w[(j+1)%W]+w[j-1])+Jnum*(w[(j+5)%W]+w[j-5]) for j in range(W)]
  ww.append(w[0])
 for r in orders:
  m=[D(sum(comb(i,l)*xy[r][l]*ww[i-l] for l in range(i+1)))/den**i for i in range(13)]
  for half in (0,1):
   u=[D(1)]+[D(0)]*12;p=[D(0)]*13;trace=[1]
   for t in range(12):
    weight=D('.04')*g[t%4]**2*(D('.5') if half and not t else 1)
    for j in range(13):p[j]+=weight*((u[j-1] if j else 0)-D(6*(Knum+Jnum))/den*u[j])
    for j in range(13):u[j]+=p[j]/(g[t%4]*g[(t+1)%4])
    trace.append(sum(a*b for a,b in zip(m,u)))
   out.append([W,half,r,*map(str,trace)])
with open('short.json','w') as f:json.dump(out,f)
