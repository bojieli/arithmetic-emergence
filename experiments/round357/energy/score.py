import sys
from statistics import mean,stdev
from itertools import product
G={}
for f in sys.argv[1:] or ['raw1.txt','raw0.txt']:
 for l in open(f):
  a=list(map(float,l.split()))
  assert len(a)==25
  key=tuple(a[:6])
  assert key not in G
  G[key]=a[6:]
def rows(r,f,g,d,t):
 return [G[r,i,f,g,d,t]for i in range(35701,35709)]
def fmt(x):return ' '.join('%.10g'%y for y in x)
def avg(y):return list(map(mean,zip(*y)))
print('r filter g sub dHx dHm dHbin dHe dK dU dE dG dgap meanPeak successes maxDrift meanDrift maxQerror sdHx sdHm')
with open('distribution.txt','w')as out,open('history.txt','w')as tr:
 print('r filter g sub t mean_peak Hx Hm Hbin He K U E G beta b0 b1 b2 b3 b4 b5 b6 b7',file=out)
 print('r filter g sub t Hx Hm Hbin He K U E maxDrift',file=tr)
 for r,f,g,d in product([1,0],[1,0],[.5,-.5,0.],[1,2,4,8]):
  if not (r,35708,f,g,d,160)in G:continue
  a=rows(r,f,g,d,0);b=rows(r,f,g,d,160)
  Δ=[[v-u for u,v in zip(x,y)]for x,y in zip(a,b)]
  m=avg(Δ);cnt=sum(v[2]<-.05 and v[3]>.05 for v in Δ)
  errs=[];qe=0.
  for t in range(0,161,8):
   x=rows(r,f,g,d,t);y=avg(x)
   if t in [0,160]:print(r,f,g,d,t,fmt(y[1:]),file=out)
   e=[abs(u[8]-v[8])for u,v in zip(a,x)];errs.append(e)
   qe=max(qe,max(abs(v[0]-1)for v in x))
   print(r,f,g,d,t,fmt(y[2:9]+[max(e)]),file=tr)
   assert max(abs(sum(v[11:])-1)for v in x)<1e-10
  maxes=list(map(max,zip(*errs)))
  print(r,f,g,d,fmt(m[2:10]+[m[9]-m[3],avg(b)[1],cnt,max(maxes),mean(maxes),qe,stdev(x[2]for x in Δ),stdev(x[3]for x in Δ)]))
  assert qe<1e-9
  if g==0:assert max(abs(v[3])for v in Δ)<1e-9
if len(sys.argv)==1:assert len(G)==8064
