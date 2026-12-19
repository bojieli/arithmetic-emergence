from math import *
import cmath
from pathlib import Path
eta=1+.04*(.2*log(84.79318771573914)-.8)
K=.20890894205034987;D=25+K;C=12*(1+K);gam=.001
lam=.21591825714206947; c=float(Path('c.txt').read_text().split()[-1])
coef=[1+eta,1+1/eta,1+1/eta,1+eta]
pot=[2*(1-cos(tau*j/5)) for j in range(5)]
def L(u,r=0,b=None):
 if b is None:b=[.5]*5
 return [K*((b[j]+b[j-1])*(v-u[j-1])+(b[j]+b[(j+1)%5])*(v-u[(j+1)%5])+2*b[j]*r*pot[j]*v) for j,v in enumerate(u)]
def T(u):return [x-y/C for x,y in zip(u,L(u))]
def init():
 x,y=[s-.04*lam for s in coef[:2]]
 theta=acos(1+((x*y)**2-(x+y)**2)/2)
 a,b=1,0
 def end(a,b):
  for u in (y,y,x):a,b=b,u*b-a
  return b
 t=(cmath.exp(1j*theta)-end(1,0))/end(0,1)
 ts=[1,t,y*t-1,y*(y*t-1)-t]
 v=1-lam/(2*K);w=(2+pot[1]-lam/K)*v-1
 mode=[x*t for t in ts for x in [1,v,w,w,v]]
 return [0.]*20+[x.real for x in mode]+[x.imag for x in mode]+[theta]
def parts(X):
 return [X[i:i+5] for i in range(0,20,5)],[[complex(X[i+j],X[i+j+20]) for j in range(5)] for i in range(20,40,5)],cmath.exp(1j*X[-1])
def residual(X,mu,A,allrows=False):
 m,q,z=parts(X)
 R=[];U=[]
 for n in range(4):
  M,Q=m[n],q[n];S=T(M)
  b=[t/sqrt(1+t*t) for t in S]
  b1=[(1+t*t)**(-1.5) for t in S]
  u=L(M);v=L(Q,1)
  sm=L(S);ss=L([t*t for t in S]);qq=L([abs(t)**2 for t in Q])
  E=[S[j]*sm[j]-.5*ss[j]+A*A*(.5*(Q[j].conjugate()*v[j]).real-.25*qq[j]) for j in range(5)]
  fm=T([gam*(b1[j]*E[j]+a)-mu*S[j] for j,a in enumerate(L(S,0,b))])
  fq=L(Q,1,b)
  for j in range(5):
   R.append(m[n-1][j]+m[(n+1)%4][j]-coef[n]*M[j]+.04*(u[j]-fm[j]))
   U.append(q[n-1][j]*(z.conjugate() if n==0 else 1)+q[(n+1)%4][j]*(z if n==3 else 1)-coef[n]*Q[j]+.04*(v[j]-gam*fq[j]))
 rows=R+[t.real for t in U]+[t.imag for t in U]
 if not allrows:rows[40]=X[40];rows.append(X[20]-1)
 return rows
def solve(X,mu,A):
 f=lambda x:residual(x,mu,A)
 for step in range(10):
  y=f(X)
  if max(map(abs,y))<1e-14:break
  cols=[]
  for j in range(61):
   a=X.copy();b=X.copy();a[j]+=1e-5;b[j]-=1e-5
   cols.append([(r-s)/2e-5 for r,s in zip(f(a),f(b))])
  mat=[[*row,-p] for row,p in zip(zip(*cols),y)]
  for j in range(61):
   k=max(range(j,61),key=lambda i:abs(mat[i][j]))
   mat[j],mat[k]=mat[k],mat[j]
   h=mat[j][j];mat[j]=[v/h for v in mat[j]]
   for i in range(61):
    if i!=j:mat[i]=[v-mat[i][j]*u for v,u in zip(mat[i],mat[j])]
  X=[v+m[-1] for v,m in zip(X,mat)]
 return X
with open('rotating.txt','w') as out:
 print('N amplitude theta phase_change max_residual tube_bound mean N_mean',file=out)
 for N in [10,20,40,80,160]:
  mu=D*(c/N)**2;A=15/N**1.5
  X=solve(init(),mu,A)
  m,q,z=parts(X)
  r=max(map(abs,residual(X,mu,A,True)));peak=max(abs(m[i][j])+A*abs(q[i][j]) for i in range(4) for j in range(5))
  mean=sum(map(sum,m))/20
  print(N,A,X[-1],X[-1]-init()[-1],r,peak,mean,N*mean,file=out)
