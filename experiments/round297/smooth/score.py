from math import tau,fsum
from cmath import exp
from collections import defaultdict
d=defaultdict(list)
peak=0
for line in open('data.txt'):
 n,q,b,j,g,t,m,p=map(float,line.split())
 row=d[int(n),int(q),int(b),g,int(t)]
 assert len(row)==j
 row.append(m)
 peak=max(p,peak)
print(len(d),peak)
def h(y,r):
 return sum(v*exp(-1j*tau*((i*r)%len(y))/len(y))for i,v in enumerate(y))/len(y)
err=[]
for line in open('ref.txt'):
 n,q,b,j,*x=map(float,line.split())
 for t in ([4] if b else [4,8]):
  err.append(abs(d[n,q,b,.032,t][int(j)]-x[int(t*n)-1]))
print('direct',len(err),max(err))
for b,t in [(0,4),(1,4),(0,8)]:
 for n in [1,2,4,8,16,32,64,128]:
  if len(d[n,2,b,.032,t])!=5*n:continue
  def v(q):return d[n,q,b,.032,t]
  print(b,t,n,*['%.5g'%x for x in (abs(h(v(1),1)),abs(h(v(1),n)),h(v(1),0).real,h(v(2),0).real-h(v(1),0).real,max(abs(y-v(-1)[-j])for j,y in enumerate(v(1))))])
assert len(d)==192 and max(err)<1e-14 and len(err)==180 and peak<1
for (n,q,b,g,t),row in d.items():
 assert len(row)==5*n
 assert max(abs(x-row[j%5]) for j,x in enumerate(row))<1e-14
 if n>1:assert abs(h(row,1))<1e-14
 if n>=8:assert abs(h(row,n))<1e-12
 if q==1:assert max(abs(y-d[n,-1,b,g,t][-j]) for j,y in enumerate(row))<1e-14
 if not g:assert row==d[n,0,b,g,t]
