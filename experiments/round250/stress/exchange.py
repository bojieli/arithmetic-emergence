"""Exploratory. Test an imposed continuum contraction against the actual stress symbol."""
from core import *
import json
from pathlib import Path
def opposite(p):return tuple(-x for x in p)
def normed(S,c):
 return [[x/S[0][0]/c**((i>0)+(j>0)) for j,x in enumerate(row)] for i,row in enumerate(S)]
def contract(A,B):
 s=[1,-1,-1,-1]
 def trace(M):return sum(s[i]*M[i][i] for i in range(4))
 return 2*sum(s[i]*s[j]*A[i][j]*B[i][j]for i in range(4) for j in range(4))-trace(A)*trace(B)
f0=shape(0)[2]**2/2
c=sqrt(2*f0*25*(1+K))/4
def trial(r,b,e,beta,axis):
 # Prepare from limiting dispersion only, no velocity inversion.
 h=.2*e
 mass=sqrt(2*f0*K*cell(r,0,0)[0][b])/.8
 gamma=1/sqrt(1-beta**2)
 u=[x/hypot(*axis) for x in axis]
 def stress(r,b,P):
  p=mode(r,b,e,P)
  return normed(kernel(r,b,e,p,opposite(p))[0],c)
 zero=stress(r,b,(0,0,0))
 P=[h*x*mass*gamma*beta/c for x in u]
 A=stress(r,b,P)
 light=stress(0,0,[h*x/c for x in u])
 v=hypot(*A[0][1:])
 # small but nonzero elastic transfer in the y direction, with zero mean y momentum
 p=mode(r,b,e,(h*mass*gamma*beta/c,.1*h,0))
 q=mode(r,b,e,(p[1],-.1*h,0))
 T,k,_,_,_=kernel(r,b,e,p,opposite(q))
 pole=sum(x*x for x in k[1:])-k[0]**2/c**2
 field=[[x/pole for x in row]for row in T]
 defect=max(abs(sum(k[i]*field[i][j]for i in range(4))) for j in range(4))/hypot(*(x for row in field for x in row))
 return dict(r=r,b=b,e=e,beta=beta,axis=axis,speed=v,binding=gamma**8*contract(A,A)**2,light=contract(zero,light),defect=defect,pole=pole,source=T[0][0])
rows=[trial(r,b,1/n,v,a) for n in (1,4,16,64,256) for r in (1,2) for b in range(5) for v in (.4,.8,.9) for a in [(1,0,0),(0,0,1),(1,1,1)]]
for n in (1,4,16,64,256):
 z=[x for x in rows if x['e']==1/n]
 print(n,max(abs(x['speed']-x['beta']) for x in z),max(abs(x['binding']-1) for x in z),max(abs(x['light']-2)for x in z),max(x['defect']for x in z),min(x['source']for x in z))
Path('exchange.json').write_text(json.dumps(rows,indent=1))
