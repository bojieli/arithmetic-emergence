from fractions import Fraction as F
from math import lcm,sqrt
from pathlib import Path
import json
h=F(1,5)
f=list(map(F,['.08804304120602668','-.08773406624564173','-.08773406624564173','.08804304120602668']))
eta=1+h*h*f[0]
e=[F(1),eta,eta,F(1)]
gam=F('.032')
def index(x,y,z):return (x%5)*25+(y%5)*5+z%5
neighbors=[(index(x-1,y,z),index(x+1,y,z),index(x,y-1,z-x),index(x,y+1,z+x)) for x in range(5) for y in range(5) for z in range(5)]
def lap(q):return [4*x-q[a]-q[b]-q[c]-q[d] for x,(a,b,c,d) in zip(q,neighbors)]
def exact(d):
 K=F('.20890894205034952')/d**2
 T=20*d
 const=[2+h*h*s for s in f]+[h*h*K,2*h*h*K*gam]
 den=lcm(*(q.denominator for q in const))
 A=list(map(int,[q*den for q in const]))
 B,C=A[-2:]
 q=[4,-1,-1,-1,-1]+[0]*120
 old=q
 U=[[0]*125 for _ in (0,1)]
 prev=U
 n=[1,0];m=[1,-1]
 hist=[]
 for t in range(T):
  hist.append(n)
  R=A[t%4];L=lap(q)
  # q,n carry den^t. Jacobian U carries den^(2t).
  U,prev=[[den*(R*x-B*y+C*N*z)-den**4*w for x,y,z,w in zip(v,lap(v),L,p)] for N,v,p in zip(n,U,prev)],U
  n,m=[R*x-(den**2 if t else den)*y for x,y in zip(n,m)],n
  q,old=[R*x-B*y-(den**2 if t else den)*z for x,y,z in zip(q,L,old)],q
 def diff(v):return v[1]+v[4]-v[2]-v[3]
 G=[F(diff(u),2*den**(2*T)) for u in U] # √5 times detector gradient
 E=[e[t%4]**2 for t in range(T)]
 P=[gam*sum(w*F(v[j],den**t) for t,(w,v) in enumerate(zip(E,hist)))/sum(E) for j in range(2)]
 det=G[0]*P[1]-G[1]*P[0]
 assert G[0]!=0 and det!=0
 out=dict(den=den,g=[float(x)/sqrt(5) for x in G],mean=list(map(float,P)),det=float(det)/sqrt(5),det_sign=1 if det>0 else -1,
  slope=float(-G[1]/G[0]),mean_along=float(det/G[0]),vacuum=float(F(diff(q),2*den**T))/sqrt(5))
 print(d,out)
 return out
if __name__=='__main__':Path('exact.json').write_text(json.dumps({d:exact(d) for d in (1,2,3)},indent=1))
