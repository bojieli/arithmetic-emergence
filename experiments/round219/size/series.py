from formula import *
import json
from pathlib import Path
def response(L):
 # Finite grid arrays for the uncharged spatial operator.
 N=L*L*(12 if L==12 else 10)
 W=N//(L*L)
 def no(x,y,w):return (x*L+y)*W+w
 def ids(i):return (i//(L*W),i//W%L,i%W)
 edge=[[no(*shift(ids(i),ax,j,L))for j in (1,-1,4,-4,5,-5)for ax in range(3)] for i in range(N)]
 def lap(x):return [k*sum(x[i]-x[j]for j in row[:6])+J*sum(x[i]-x[j]for j in row[12:])for i,row in enumerate(edge)]
 def P(x):return [v-l/C for v,l in zip(x,lap(x))]
 zero=[0.]*N
 X=[1.]+[0.]*(N-1);Y=zero;Z=zero
 px=py=pz=zero
 out=[]
 for n,g in enumerate([1,r]):
  fac=dt**2/eps**2*(.5 if n==0 else 1)*g**2
  div=g*r
  V=P(X);aa=[];ab=[];bb=[]
  for i,row in enumerate(edge):
   a=b=c=0
   for l,j in enumerate(row[:12]):
    w=k*(.8 if l<6 else .2)
    dx=X[i]-X[j];dv=V[i]-V[j];v=V[i]+V[j]
    a+=.5*w*dx**2;b+=w*v*dx;c+=w*(v*dv+.5*dv**2)
   aa.append(g*a);ab.append(g*b);bb.append(g*c)
  def advance(x,p,f):
   u=[u+fac*(y-z)for u,y,z in zip(p,f,lap(x))]
   return [v+w/div for v,w in zip(x,u)],u
  X,px=advance(X,px,zero)
  Y,py=advance(Y,py,[a+b for a,b in zip(P(aa),ab)])
  Z,pz=advance(Z,pz,P(bb))
  out.append([X[0],Y[0],Z[0]])
 return out
dt=.025
def rat(coeff,m):
 (x,a,b),(y,c,d)=coeff
 return ((m-1)*c+d)/((m-1)*a+b)
def decide(coeff,h,u,v):
 a=u-h*coeff[0][0];b=v-h*coeff[1][0]
 if abs(a)<=1e-14:return 0,0,0
 y=b/a
 t={m:rat(coeff,m) for m in range(1,17)}
 i=min(t,key=lambda m:abs(t[m]-y))
 sep=min(abs(t[m]-t[i])for m in t if m!=i)
 return (i if abs(t[i]-y)<.45*sep else 0),i,y
if __name__=='__main__':
 coeffs={}
 for L in (12,14,18):
  cols=response(L);coeffs[L]=cols
  (x,a,b),(y,c,d)=cols
  print(L,cols,'det',a*d-b*c,'min spacing',min(abs(rat(cols,i+1)-rat(cols,i))for i in range(1,16)))
  print([rat(cols,i)for i in range(1,17)])
 Path('coeff.json').write_text(json.dumps(coeffs))
