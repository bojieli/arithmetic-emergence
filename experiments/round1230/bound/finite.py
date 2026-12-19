import numpy as np, math as f,csv
from scipy.special import roots_legendre
from scipy.linalg import eigh
from full import *
def grid(K,m,T,d,ref):
 b=m/(2*c); eta=f.asinh(b/K)
 coeff=2*R*K*d/f.pi
 V2=(1+(m*m+c*c*(K*K+b*b))/(m*m-c*c*b*b))/2
 nk=f.ceil(((c*T+2*R)*b+f.log(4*V2*coeff*1e12/(1-f.exp(-eta))))/(2*eta))+ref*20
 nx=f.ceil((2*K*R*f.sinh(1)+f.log(4*coeff*1e12/(1-f.exp(-1))))/2)+ref*10
 u,w=roots_legendre(nk);x,h=roots_legendre(nx)
 return K*u,K*w,R*x,R*h
def vector(k,m,s):
 w=np.hypot(m,c*k)
 return np.stack([-1j*s*np.ones_like(k),m/w,1j*c*k/w])/np.sqrt(2)
def bound(K,m,T,d,ref):
 k,a,x,h=grid(K,m,T,d,ref)
 y=np.exp(1j*np.outer(x,k))*np.sqrt(np.outer(h,a)/(4*np.pi))
 blocks=[]
 w=np.hypot(m,c*k)
 for s in (1,-1)[:d]:
  M=(vector(k,m,s)[:,None,:]*y).reshape(-1,len(k))
  blocks.append(np.vstack([M*np.exp(1j*s*w*t) for t in (T/2,-T/2)]))
 B=np.hstack(blocks)
 C=B@B.conj().T
 e,Z=eigh(C,subset_by_index=[len(C)-1]*2)
 z=Z[:,0]
 v=B.conj().T@z/np.sqrt(e[0])
 P=2*np.sum(abs(B@v).reshape(2,-1)**2,axis=1)
 mid=2*np.linalg.norm(sum((B[:len(C)//2,i*len(k):(i+1)*len(k)]@(v[i*len(k):(i+1)*len(k)]*np.exp(-1j*s*w*T/2))) for i,s in enumerate((1,-1)[:d])))**2
 return dict(K=K,m=m,T=T,d=d,ref=ref,nx=len(x),nk=len(k),opt=e[0],start=P[0],end=P[1],mid=mid,res=np.linalg.norm(C@z-e[0]*z))
if __name__=='__main__':
 with open('finite.csv','w') as f0:
  for m in (m1,mc):
   for T in (256,2000):
    for K in (.125,1/3,1):
     for d in (1,2):
      for ref in range(2):
       row=bound(K,m,T,d,ref)
       if not f0.tell():
        w=csv.DictWriter(f0,fieldnames=row);w.writeheader()
       w.writerow(row);f0.flush()
      print(m,T,K,d,row['opt'],row['mid'],flush=True)
