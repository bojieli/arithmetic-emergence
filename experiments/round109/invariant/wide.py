"""Independent sparse recurrence in Python Decimal. Spatial quotient w−Lz."""
from decimal import Decimal as D,getcontext
from pathlib import Path
from functools import lru_cache
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
import math,json
K=D('.20890894205034952')
C=12*(1+K)
dt2=D('.04')
A=D('84.79318771573914')
N=60
period=12
zero=D(0);one=D(1)
tau=D('6.283185307179586476925286766559005768394338798750211641949889184615632812572417997256069650684234135964296173026564613294187689219101164463450718816256962234900568205403877')
def trig(n):
 x=tau*n/N
 if x>tau/2:x-=tau
 s=a=one
 for k in range(2,251,2):
  a*=-x*x/(k*(k-1));s+=a
  if abs(a)<D('1e-145'):break
 return s
def clean(v):return {i:z for i,z in v.items() if z}
def comb(*pairs):
 out=defaultdict(D)
 for alpha,v in pairs:
  for i,a in v.items():out[i]+=alpha*a
 return clean(out)
def prod(u,v):
 return {i:z*v[i] for i,z in u.items() if i in v}
def avg(u):
 G=defaultdict(D)
 for (x,y,j),a in u.items():G[x,y,j%period]+=a
 return {(x,y,l):v/5 for (x,y,j),v in G.items() if v for l in range(j,N,period)}
@lru_cache(100000)
def borders(i,q):
 x,y,j=i
 return [(h,k) for d in (1,-1,5,-5) for k in (K if abs(d)==1 else one,) for h in [((x+d)%10,y,j),(x,(y+d)%100,(j-q*x*d*period)%N),(x,y,(j+d)%N)]]
def lap(u,q):
 out=defaultdict(D)
 for i,z in u.items():
  out[i]+=C*z/2
  for h,k in borders(i,q):out[h]-=k*z
 return clean(out)
def trial(par):
 a,b,q,e,g,prec=par
 getcontext().prec=prec
 g=D(g);e=D(e)
 @lru_cache(None)
 def f(z):return z*(D('.2')*max(abs(z),D('1e-50')).ln()-one) if z else zero
 cosine=[trig(i) for i in range(N)]
 d=[10,6,2,-2,-6][b]
 u={}
 for x in range(10):
  for i in range(N):
   if x%5==a:u[x,12,i]=e*cosine[4*i%N]
   if b>=0:u[x,12+d,i]=e*cosine[3*i%N]
 def T(v):return comb((one,v),(-one/C,lap(v,q)))
 old={};bg=prev=A
 rows=[]
 for t in range(3):
  p=avg(u)
  w=comb((one,u),(-one,p))
  lw=lap(w,q)
  density=prod(w,lw)
  charge=sum(density.values(),zero)*10/N
  field=sum(u.values(),zero)*10/N
  rows.append((str(charge),str(field)))
  if t==2:break
  # Counter mean removed in the two charged gradient terms algebraically.
  s=T(p)
  grad=comb((one,T(avg(density))),(one,prod(s,lw)),(one,lap(prod(s,w),q)))
  local={}
  for i,z in u.items():
   v=-bg if sum(i)%2 else bg
   local[i]=f(v+z)-f(v)
  old,u=u,comb((D(2),u),(-one,old),(-dt2,lap(u,q)),(dt2,local),(dt2*g,grad))
  bg,prev=2*bg-prev+dt2*(f(bg)-C*bg),bg
 return dict(case=par,records=rows)
if __name__=='__main__':
 jobs=[(a,2,1,e,'.001',100)for e in ['1','2','4','10']for a in [0,1,2,-1]]
 jobs+=[(0,-1,1,e,'.001',100) for e in ['1','2','4','10']]
 jobs+=[(a,b,1,'10','.001',100)for a in [0,1,2]for b in [1,0]]
 jobs+=[(a,2,1,'10','.001',130)for a in [0,1,2]]
 jobs+=[(a,2,1,'10','0',100)for a in [0,1,2]]
 with ProcessPoolExecutor(4) as pool:
  out=[]
  for row in pool.map(trial,jobs):
   out.append(row)
   print(row['case'],row['records'][2][0][:48],row['records'][2][1][:38],flush=True)
 Path('wide.json').write_text(json.dumps(out,indent=1))
