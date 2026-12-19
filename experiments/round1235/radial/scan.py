from energy import *
from base import gram,top
def design(m,K,alpha,h=128):
 k,w=gl(64,0,K)
 o,Q,V=gram(k,w,m)
 G=(Q+V)*.5
 M=G*((1-alpha)+alpha*np.cos((o[:,None]-o)*h))
 val,v=top(M)
 return np.polynomial.legendre.legfit(2*k/K-1,v/np.sqrt(w),28)
def install(z):
 import spectra
 spectra.coeff=np.array(z)
def scan():
 for a in [.62,.68,.72,.74,.76,.78,.8,.82]:
  install([design(m,.2,a) for m in masses])
  for i in [0,1]:
   print(a,i,free(i,32).min(),*[min(row['ratio'] for row in run(i,r,22,(11,14,8,10),[0,64,120,124,128,132,136,180,256])) for r in [.8,1.25]],timing(i,1.25,36,16)[0][960],flush=True)
if __name__=='__main__':scan()
