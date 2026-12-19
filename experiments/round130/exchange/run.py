from fractions import Fraction as F
from itertools import product
import json,math
from pathlib import Path
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def features(u,v):
 x,y,w=dot(u,u),dot(v,v),dot(u,v)
 return [F(1),x+y,w,x*y,w*w]
def boost(u,n,c,s):
 p=dot(n,u);e=c+s*p
 return tuple((x+((c-1)*p+s)*h)/e for x,h in zip(u,n)),e
def rref(rows):
 a=[list(map(F,row)) for row in rows];i=0
 for j in range(len(a[0])):
  k=next((k for k in range(i,len(a)) if a[k][j]),None)
  if k is None:continue
  a[i],a[k]=a[k],a[i]
  a[i]=[q/a[i][j] for q in a[i]]
  for k in range(len(a)):
   if k!=i and a[k][j]:a[k]=[x-a[k][j]*y for x,y in zip(a[k],a[i])]
  i+=1
 return a[:i]
zero=(F(0),)*3
unit=[tuple(F(i==j)for j in range(3))for i in range(3)]
def diff(u,v,n,c,s):
 a,e=boost(u,n,c,s);b,f=boost(v,n,c,s)
 return [x-y*e**2*f**2 for x,y in zip(features(u,v),features(a,b))]
train=[tuple(F(i,3)for i in u)for u in [(0,0,0),(1,0,0),(0,-2,0),(1,1,1)]]
rows=[diff(u,v,n,F(5,4),F(3,4))for u,v,n in product(train,train,unit)]
red=rref(rows);assert len(red)==3
data={'rank':len(red),'boost_only':[[str(v)for v in r]for r in red]}
eq=[r+[0]for r in red]+[features(zero,zero)+[1]]
assert len(rref(eq))==4
cal=rref(eq+[features(zero,unit[0])+[2]])
w=[row[-1]for row in cal];assert w==[1,1,-4,-1,2]
data['fit']=list(map(int,w))
test=[tuple(F(x,2)for x in t) for t in product(range(-2,3),repeat=3) if sum(x*x for x in t)<=4]
count=0
for c,s,axis in [(F(13,12),F(5,12),(1,2,-2)),(F(17,8),F(-15,8),(2,-2,1))]:
 n=tuple(F(k,3) for k in axis)
 assert c*c-s*s==dot(n,n)==1
 for u,v in product(test,repeat=2):
  assert dot(w,diff(u,v,n,c,s))==0
  count+=1
data['holdouts']=count
def K(u,v):return dot(w,features(u,v))
assert all(K(u,u)==(1-dot(u,u))**2 for u in test)
data['null']=[int(K(unit[0],v))for v in [unit[0],unit[1],tuple(-x for x in unit[0])]]
basis=[zero]+[tuple(sign*t/2 for t in x)for sign in (1,-1)for x in unit]+[tuple((x+y)/2 for x,y in zip(unit[i],unit[(i+1)%3]))for i in range(3)]
A=[[K(x,y)for x in basis] for y in basis];signs=[]
while A:
 k=next(j for j in range(len(A))if A[j][j])
 A[k],A[0]=A[0],A[k]
 for row in A:row[0],row[k]=row[k],row[0]
 a=A[0][0];signs.append(str(a))
 A=[[A[i][j]-A[i][0]*A[0][j]/a for j in range(1,len(A))]for i in range(1,len(A))]
data['pivots']=signs;assert sum(F(x)>0 for x in signs)==6
# PSD cost when a static body couples to a probe at relative response 1+v^2.
data['min_factor']={str(x):((1+x*x)/(1-x*x))**4 for x in [.2,.4,.6,.68,.9,.99]}
for x in [.2,.4,.6,.68,.9,.99]:
 for t in [0,.001,.01,.1,.5,1]:
  k=(1-t)*(1-x*x)**2+t
  assert k+1e-15>=((1-t)*(1-x*x)+t)**2
print(data)
Path('results.json').write_text(json.dumps(data,indent=2))
