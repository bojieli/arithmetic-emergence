import numpy as np,csv
from scipy.special import j0,j1,roots_legendre
from scipy.linalg import eigh
from full import *
def block(m,t,x,w):
 d=np.subtract.outer(x,x)/c
 j=np.sqrt(t*t-d*d)
 a=-j1(m*j)/j
 b=j0(m*j)
 return np.block([[(t+d)*a,-b],[b,(t-d)*a]])*np.tile(np.sqrt(np.outer(w,w)),(2,2))*m/(2*c)
def matrix(m,T,N,n):
 x,w=roots_legendre(n)
 x*=R; w*=R
 A=np.eye(2*n*N)
 for k in range(1,N):
  B=block(m,T*k/(N-1),x,w)
  for i in range(N-k):
   j=i+k
   A[2*n*j:2*n*(j+1),2*n*i:2*n*(i+1)]=B
 A=A+np.tril(A,-1).T
 return A
def dirac(m,T,N,n):
 A=matrix(m,T,N,n)
 e=eigh(A/N,eigvals_only=True,subset_by_index=[len(A)-1]*2)[0]
 return e
if __name__=='__main__':
 with open('dirac.csv','w') as f0:
  w=csv.writer(f0);w.writerow(['m','T','N','n','avg','analytic'])
  for m in (m1,mc):
   for T,N in [(256,2)]+[(2000,N) for N in (2,3,4,5,6,8,10,12,16,20)]:
    p,q=[dirac(m,T,N,n) for n in (14,24)]
    print(m,T,N,p,q,whole(m,T))
    w.writerow([m,T,N,24,q,whole(m,T)])
