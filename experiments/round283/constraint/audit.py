import sys,random
sys.path.insert(0,'../backreaction')
from dynamics import *
I=range(4)
def panel():
 for r in (1,-1,2,-2):
  for n in (1,4):
   target=features(r,0,1/n,(0,0,0))[0]+3.90*(1+K-K/n**2)
   pts=[at(r,n,delta*x/3,delta*y/3,target) for x,y in box(1,1,3)]
   for j,(p,q) in enumerate(zip(pts,pts[1:]+pts[:1])):
    yield (r,n,j),create(r,n,p,q)
def pairforce(info,U):
 theta,w,z,F,P=info
 t=exp(-1j*theta);a=inner(P,rev(U))/w
 Q=unpack(force(F,(1,conj(t)),(1,t)))
 L=unpack(force(F,(1,t),(1,conj(t))))
 D=[a*(L[0][0]-Q[0][0])/(t-conj(t))]
 D.extend(a*(conj(t)**2*L[0][i]-t**2*Q[0][i])/(t-conj(t))for i in range(1,4))
 return D,2j*cos(theta)*Q[0][0]*a
def predict(info,d,phi):
 U=vector(plus(info[0][4],info[1][4],exp(1j*phi)),1/dot(d,d))
 da,la=pairforce(info[0],U);db,lb=pairforce(info[1],U)
 return plus(da,db),la+lb
def defect(info,d,X,Y):
 # X,Y samples at n-1,n,n+1,n+2
 th,w,z,F,P=info
 def f(x,y):return force(F,x,y)
 shifts=[f(X[i:i+2],Y[i:i+2])for i in range(3)]
 lhs=divergence(*shifts,d)
 def split(x,forward):
  if forward:
   base=(x[2],z*x[2]-x[1])
   return base,(0,x[3]-base[1])
  base=(z*x[1]-x[2],x[1])
  return base,(x[0]-base[0],0)
 def change(forward):
  x,u=split(X,forward);y,v=split(Y,forward)
  return unpack(plus(plus(f(x,v),f(u,y)),f(u,v)))[0]
 rhs=(change(True)[0],*[-v for v in change(False)[1:]])
 return length(plus(lhs,rhs,-1)),length(lhs)
def observe(info,d,phi,g,N):
 records=list(trajectory(info,d,phi,g,N))
 C=[divergence(*r[3:6],d)for r in records]
 S=[r[8]for r in records];div=[divergence(*S[i-1:i+2],d)for i in range(1,N)]
 L=dot(d,d)
 rec=max(length(tuple(a-(2-L)*b+c-g*s for a,b,c,s in zip(C[i+1],C[i],C[i-1],Ds)))for i,Ds in enumerate(div,1))
 return div,C,rec
if __name__=='__main__':
 key,(info,d)=next(panel());print(key,d)
 a,l=predict(info,d,0.)
 print('forecast',a,l,dot(d,a[1:]))
 for g in (.004,.002,.001,.0005):
  x,y,z=observe(info,d,0.,g,8)
  print(g,vector(x[0],1/g**2),z)
