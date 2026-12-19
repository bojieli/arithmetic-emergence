"""Recover four-tick cosine moments from one R207 centered impulse."""
import math,json,sys
from estimate import r,weights
g=[1,r,r,1]
def mult(a,c):
 # Coefficients of (c−x) times a polynomial in the centered basis Y_n.
 b=[0.]*(len(a)+1)
 b[0]=(c-2*r)*a[0]
 b[1]=2*a[0]
 for j in range(1,len(a)):
  b[j-1]+=a[j]
  b[j]+=(c-1-g[(j+2)%4]/g[j%4])*a[j]
  b[j+1]+=a[j]
 return b
A=1+r;B=1+1/r
def twiceT(a):
 # 2+(A−x)^2 (B−x)^2 −(A+B−2x)^2
 b=mult(mult(mult(mult(a,A),B),A),B)
 for j,v in enumerate(mult(mult(a,(A+B)/2),(A+B)/2)):b[j]-=4*v
 for j,v in enumerate(a):b[j]+=2*v
 return b
rows=[[1],[x/2 for x in twiceT([1])]]
for i in range(2,225):
 b=twiceT(rows[-1])
 for j,v in enumerate(rows[-2]):b[j]-=v
 rows.append(b)
def combine(w):
 v=[0.]*(4*len(w)-3)
 for x,row in zip(w,rows):
  for j,y in enumerate(row):v[j]+=x*y
 return [x*g[j%4]/sum(w) for j,x in enumerate(v)]
def filters(j):
 return {t:combine(w[:j+1]) for t,w in weights.items() if t<=8 or j>40}
def apply(v,u):return math.fsum(a*b for a,b in zip(v,u))
def check(correct,centered,bank):
 err=[];x={}
 for t,v in bank.items():
  w=weights[t][:len(correct)//4+1]
  c=[correct[0]]+[(correct[j-1]+correct[j])/2 for j in range(4,len(correct),4)]
  x[t]=apply(v,centered)
  err.append(abs(x[t]-apply(w,c)/sum(w)))
 return [max(err)]+[math.log2(x[t]/x[4*t]) for t in (1,2)]
out={}
for L in [10,80]:
 bank=filters(224 if L==10 else 40)
 out[str(L)]={'filter_norm':{t:sum(map(abs,v)) for t,v in bank.items()}}
 if L==10:
  def read(filename):
   d={}
   for line in open(sys.argv[1]+'/'+filename):
    a,h,z,*u=map(float,line.split())
    d[(a,h,z)]=u
   return d
  centered=read('centered')
  for k,v in read('direct.txt').items():
   row=check(v,centered[k],bank)
   if k[1]==0:assert row[0]<1e-10
   out[str(L)][str(k)]=row
 else:
  signals={}
  for line in open('neutral.txt'):
   l,h,half,*u=map(float,line.split())
   if l==L:signals[h,half]=u
  for amp in (0,.01,.47):
   row=check(signals[amp,0],signals[amp,1],bank)
   if not amp:assert row[0]<1e-10
   out[str(L)][str(amp)]=row
print(json.dumps(out,indent=2))
