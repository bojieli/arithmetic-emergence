from collections import defaultdict
from decimal import Decimal as D,getcontext
getcontext().prec=55
r=1+D('.04')*(D('.2')*D('84.79318771573914').ln()-D('.8'))
k=D('0.20890894205034952')/64;J=1+63*k;C=12*(J+k)
g=[1,r,r,1,1]
o=(7,8,4,0)
def source(split):
 def step(i,j,n):
  x,y,w,z=i
  if j==0:x=(x+n)%18
  if j==1:y=(y+n)%18;z=(z+3*n*x)%9
  if j==2:
   t,w=divmod(w+n,10)
   z=3*(z//3)+(z+t)%3 if split else (z+t)%9
  return x,y,w,z
 u={o:D(1)};p=defaultdict(D)
 for t in range(3):
  force=defaultdict(D)
  for i,v in u.items():
   for j in range(3):
    for n,c in [(1,k),(-1,k),(5,J),(-5,J)]:
     force[step(i,j,n)]+=v*c;force[i]-=v*c
  for i,v in force.items():
   p[i]+=D('.04' if t else '.02')*g[t]**2*v
   u[i]=u.get(i,D(0))+p[i]/(g[t]*g[t+1])
 def density(i):
  total=D(0)
  for z in range(9):
   a=(*i[:3],z)
   for j in range(3):
    for n,c in [(1,4),(-1,4),(4,1),(-4,1)]:
     total+=c*(u.get(a,0)-u.get(step(a,j,n),0))**2
  return k*total/90
 d=density(o)
 return D('.04')*(d+sum(c*(density(step(o,j,n))-d)/C for j in range(3) for n,c in [(1,k),(-1,k),(5,J),(-5,J)]))
a=source(True)-source(False)
print(a,'predicted',a*D('.032'))
for name in ('ld','dd'):
 vals=[l.split() for l in open(name+'.txt')]
 errors=[abs(D(v)/a-1) for b,c,n,v in vals if n=='4']
 print(name,'worst relative error',max(errors))
 if name=='dd':
  assert len(errors)==8 and max(errors)<D('.0001')
  assert all(abs(D(v))<D('1e-26')for _,_,n,v in vals if n!='4')
