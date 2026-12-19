import math,cmath,itertools
from pathlib import Path
K=.20890894205034952;k=K/64;J=1+K-k
r=1+.04*(.2*math.log(84.79318771573914)-.8)
h=.02/r
roots=[cmath.exp(-1j*math.tau*j/5) for j in range(5)]
def read(data,m):
 amp=[.1,.07][m-1]
 x=math.tau/50 if m==1 else 0
 L=2*sum(c*(1-math.cos(j*x)) for j,c in [(1,k),(5,J)])
 observed=sum(u*roots[m*z%5] for z,u in enumerate(data))*.4/amp
 return 1+(observed-1+h*L)/(h*(k+J))
for key,group in itertools.groupby(Path('raw.txt').read_text().splitlines(),lambda l:l.split()[:3]):
 W,g,d=key
 errs=[];dev=[];labels=set();correct=0
 for line in group:
  nums=list(map(float,line.split()))
  a,b=divmod(int(nums[3]),5)
  if d=='0':dev.append(nums[4])
  pair=[]
  for m in range(1,2+int(d)):
   v=read(nums[5:],m)
   target=[(a+b)%5,2*b%5][m-1] if W=='10' else 0
   errs.append(abs(v-roots[target]))
   pair.append(min(range(5),key=lambda i:abs(v-roots[i])))
  labels.add(tuple(pair))
  if len(pair)==2:
   bh=3*pair[1]%5
   correct+=((pair[0]-bh)%5,bh)==(a,b)
 print(key,len(labels),correct,max(errs),max(dev,default=0))
 assert len(labels)==(1 if W=='20' else 5 if d=='0' else 25)
 assert max(errs)<1e-10 and max(dev,default=0)<1e-12
 if W=='10' and d=='1':assert correct==25
