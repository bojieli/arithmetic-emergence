from decimal import Decimal as D,getcontext
from pathlib import Path
import json
getcontext().prec=55
K=D('.20890894205034952')
e=1+D('.04')*(D('-.8')+D('.2')*D('84.79318771573914').ln())
ih=(1+2/e+1/e**2)/4
a2=(1+e**2)*ih/2
a3=(1+e**3)*ih/2
a5=(1+e**5)*ih/2
def cos(j):
 return D(1) if j%5==0 else (D(5).sqrt()*(1 if j%5 in (1,4) else -1)-1)/4
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def apply(A,v):return [dot(r,v) for r in A]
def solve(A,x):
 m=[r[:]+[y] for r,y in zip(A,x)]
 for j in range(len(m)):
  k=max(range(j,len(m)),key=lambda i:abs(m[i][j]))
  m[j],m[k]=m[k],m[j]
  m[j]=[a/m[j][j] for a in m[j]]
  for i in range(len(m)):
   if i!=j:m[i]=[a-m[i][j]*b for a,b in zip(m[i],m[j])]
 return [r[-1] for r in m]
def matrix(r,s):
 M=[]
 for i in range(5):
  row=[D(0)]*5
  for j in ((i+1)%5,i-1):
   row[j]=-K*(s[i]+s[j])
   row[i]-=row[j]
  row[i]+=4*K*(1-cos(r*i))*s[i]
  M.append(row)
 return M
def lowest(H,seed=None):
 v=seed or [D(1)]*5
 inverse=[solve(H,[D(i==j) for i in range(5)]) for j in range(5)]
 for i in range(1000):
  Hv=apply(inverse,v)
  y=Hv
  n=dot(y,y).sqrt()
  y=[x/n for x in y]
  err=max(abs(a-b) for a,b in zip(v,y))
  v=y
  if err<D('1e-37'):break
 else:raise ValueError('iteration')
 return dot(v,apply(H,v)),v
def field(d,t):
 if not t:return [D('.003')]*5
 _,*data=map(D,Path(f's{d}.dat').read_text().splitlines()[2*d*t].split())
 _,q=lowest(matrix(1,[a2/2]*5))
 m=[K/4*((x-q[j-1])**2+(x-q[(j+1)%5])**2+4*(1-cos(j))*x*x)/q[0]**2 for j,x in enumerate(q)]
 return [sum(data[k]*(1 if k==0 else 2)*cos(k*j)*sum(cos(k*l)*x for l,x in enumerate(m))/5 for k in range(3)) for j in range(5)]
def terms(r,s):
 H=matrix(r,[a2/2]*5);A=matrix(r,[-a3*x for x in s]);B=matrix(r,[a5*x**3/2 for x in s])
 l,v=lowest(H);f=apply(A,v);l1=dot(v,f)
 border=[[y-l*(i==j) for j,y in enumerate(row)]+[v[i]] for i,row in enumerate(H)]+[v+[D(0)]]
 u=solve(border,[-x+l1*y for x,y in zip(f,v)]+[D(0)])[:5]
 out=dict(first=l1/(2*l),direct=dot(v,apply(B,v))/(2*l),mix=dot(f,u)/(2*l),root=-l1*l1/(8*l*l))
 out['second']=out['direct']+out['mix']+out['root']
 for g in ['.032','.064']:
  p=D(g)**2
  b=[a2/2-p*ih*x*(1/(1+p*x*x).sqrt()+e**3/(1+p*e**2*x*x).sqrt())/2 for x in s]
  e1=lowest(matrix(r,b),v)[0]
  out[g]=(e1/l).sqrt()-1
 return out
def study(d,t):
 f=field(d,t)
 q=[[terms(r,f[j:]+f[:j]) for j in range(5)] for r in (1,2)]
 diff={k:sum(x[k]-y[k] for x,y in zip(*q))/5 for k in q[0][0]}
 print(d,t,*(float(diff[k]) for k in ('first','direct','mix','root','second','.032','.064')))
 return dict(field=f,modes=q,difference=diff)
if __name__=='__main__':
 out={d:{t:study(d,t) for t in (0,40,80)} for d in (5,10,20)}
 Path('static.json').write_text(json.dumps(out,default=str,indent=1))
