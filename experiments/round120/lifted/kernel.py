from math import pi,cos,sin,atan2
from cmath import exp
import json
L=50
def phase(x):return exp(2j*pi*(x%25)/25)
def eigvals(A):
 n=len(A)
 for _ in range(500):
  m,i,j=max((abs(A[i][j]),i,j) for i in range(n) for j in range(i))
  if m<1e-14:return sorted(A[i][i] for i in range(n))
  t=.5*atan2(2*A[i][j],A[j][j]-A[i][i])
  c,s=cos(t),sin(t)
  for k in range(n):
   A[k][i],A[k][j]=c*A[k][i]-s*A[k][j],s*A[k][i]+c*A[k][j]
  for k in range(n):
   A[i][k],A[j][k]=c*A[i][k]-s*A[j][k],s*A[i][k]+c*A[j][k]
 raise ArithmeticError
def projected(b,weighted=False):
 def label(x,y):return 5*(x%5)+y%5
 def vec(x,y):return phase(-b*(x%5)*((y%L)//5)*5)
 def f(i):return .36+sin(i+1.2) if weighted else .5
 def edge(i,j):return f(i)+f(j)
 A=[[0j]*25 for _ in range(25)]
 target=[[0j]*25 for _ in range(25)]
 residual=0
 wgt=1./((L//5)**2)
 for x in range(L):
  for y in range(L):
   i=label(x,y);u=vec(x,y)
   for dx,dy in ((1,0),(0,1),(-1,0),(0,-1)):
    residual=max(residual,abs(u-phase(5*b*x*dy)*vec(x+5*dx,y+5*dy)))
    j=label(x+dx,y+dy)
    w=edge(i,j)*wgt
    A[i][i]+=w
    A[i][j]-=w*u.conjugate()*phase(b*x*dy)*vec(x+dx,y+dy)
 for x in range(5):
  for y in range(5):
   i=label(x,y)
   for dx,dy in ((1,0),(0,1),(-1,0),(0,-1)):
    j=label(x+dx,y+dy)
    target[i][i]+=edge(i,j)
    if b%5==0:target[i][j]-=edge(i,j)*phase(b*x*dy)
 error=max(abs(x-y) for row,ref in zip(A,target) for x,y in zip(row,ref))
 return residual,error
def bands(b):
 if b%5:return [4.]*25
 return sorted(z for k in range(5) for z in eigvals([[4-2*cos(2*pi*(b*x/25+k/5)) if x==y else -1. if (x-y)%5 in [1,4] else 0. for y in range(5)] for x in range(5)]))
def launch(b,kind):
 # Squared norm fraction after transverse projection alone.
 proj=[0j]*25;total=0
 for x in range(L):
  for y in range(L):
   v=int((kind==0 and y==18) or (kind==1 and y==8 and x%25==2) or (kind==2 and y==8 and x%5==2))
   proj[5*(x%5)+y%5]+=v*phase(b*(x%5)*(y//5)*5)
   total+=v
 return sum(abs(v)**2 for v in proj)/((L//5)**2*total)
rows=[]
for b in range(25):
 res,err=projected(b)
 _,weighted=projected(b,True)
 rows.append(dict(b=b,res=res,err=err,weighted=weighted,spec=bands(b),fraction=[launch(b,i) for i in [0,1,2]]))
for k in [0,1,5,10]:print(k,rows[k])
for key in ['res','err','weighted']:print(key,max(r[key] for r in rows))
for k in [4,5]:
 print('W',k,'projection',abs(sum(exp(2j*pi*k*n/16) for n in range(16))/16),'eigenvalue',4*sin(pi*k/16)**2)
with open('kernel.json','w') as f:json.dump(rows,f,allow_nan=False)
