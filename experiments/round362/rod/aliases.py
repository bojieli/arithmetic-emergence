from graph import symbol
from itertools import product
import numpy as np,json
from math import pi
def folded(p,tau):
 R=range(5)
 q=2*pi/5
 sym=[symbol(k)for k in p]
 delta=[complex(np.exp(1j*q*j))for j in R]
 def scalar(d,i):
  D,dD,H,h,*_=sym[d]
  return (H,p[d]*h)if not i else (2-2*(D*delta[i]).real,-2*(dD*delta[i]).real*p[d])
 out=[]
 for z,j in product(R,R):
  X=np.roll(np.eye(5),-1,axis=0);Y=np.diag([delta[(j+tau*z*i)%5]for i in R])
  if tau*z:
   H=4*np.eye(5,dtype=complex);dH=H*0
   for U,F,k in zip((X,Y),sym,p):
    A=U*F[0];B=U*F[1]
    H-=A+A.conj().T;dH-=k*(B+B.conj().T)
   m,V=np.linalg.eigh(H);dm=np.diag(V.conj().T@dH@V).real
  else:
   m,dm=np.array([np.add(scalar(0,i),scalar(1,j))for i in R]).T
  for w in R:
   H,h=scalar(2,w)
   out.extend(zip(m+H,dm+h))
 return np.array(out).T
def run(tau,improved):
 mass0,_=folded(np.zeros(3),tau)
 mask=mass0>.01
 assert len(mask)==625 and sum(~mask)==(1 if tau else 5)
 n=np.array([1.,2.,3.]);n/=np.linalg.norm(n)
 rows=[]
 for r in [.16,.08,.04,.02,.01]:
  p=n*r;M,dM=folded(p,tau)
  G=dG=0.
  for k in p:
   z,dz=symbol(k)[-2:]
   G+=(z+improved*(z*z/12+z**3/90))/25
   dG+=k*dz*(1+improved*(z/6+z*z/30))/25
  error=abs(G-dG/2-dM/2)/(M+G)
  rows.append([r,float(max(error[~mask])),float(max(error[mask]))])
 print('twist',tau,'improved',improved,'zero branches',sum(~mask),'rows',rows,'gapped order',np.log2(rows[-2][2]/rows[-1][2]))
 return rows
json.dump([run(t,j)for t,j in product(range(2),range(2))],open('aliases.json','w'),indent=1)
