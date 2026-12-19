from rank import *
from math import sqrt,fsum
def dot(a,b):return fsum(x*y for x,y in zip(a,b))
def solve(A,g):
 n=len(g)
 r=[a+[b] for a,b in zip(A,g)]
 for j in range(n):
  t=max(range(j,n),key=lambda i:abs(r[i][j]))
  r[t],r[j]=r[j],r[t]
  r[j]=[x/r[j][j] for x in r[j]]
  for i in range(n):
   if i!=j:r[i]=[x-r[i][j]*y for x,y in zip(r[i],r[j])]
 return [x[-1] for x in r]
def bound(d,L,Q):
 J=[r[:L] for r in Q[:-1]];G=Q[-1][:L]
 s=sqrt(8/5)*1.e-8
 cols=list(zip(*J))
 A=[[dot(u,v)+(s/.006)**2*(i==j) for i,u in enumerate(cols)] for j,v in enumerate(cols)]
 a=solve(A,G)
 w=[dot(v,a) for v in J]
 e=[z-dot(c,w) for z,c in zip(G,cols)]
 norm=sqrt(dot(w,w));noise=s*norm;bias=.006*max(map(abs,e))
 print(d,L,noise,bias,noise+bias)
 return dict(weights=w,norm=norm,noise=noise,bias=bias,upper=noise+bias)
if __name__=='__main__':
 out={}
 for d in (1,2,3):
  q=system(d)
  out[d]=dict(all=bound(d,len(q),q),smooth=bound(d,9,q))
 Path('bound.json').write_text(json.dumps(out,indent=1))
