from sensor import *
from config import tags,carriers
def transform(d):
 n=600*d
 x=np.arange(n)*.2/d;x[x>60]-=120
 k=np.arange(n//2+1)*2*np.pi/120
 m=sum(k<=80.)
 P=[]
 for f in carriers:
  p=np.fft.rfft(bump(20.,f,x)[0]).real*2/n
  p[0]*=.5;p[-1]*=.5
  print(d,f,'discard',sum(abs(p[m:])),flush=True)
  assert sum(abs(p[m:]))<1.e-9
  P.append(p[:m])
 weights=np.array(P)[:,None,:]*np.cos(np.outer(planes,k[:m]))
 K=K0/d**2;H=1+K0-K
 B=.16*(K*np.sin(.1*k[:m]/d)**2+H*np.sin(.5*k[:m]/d)**2)
 M=matrix(tags)
 M0=matrix(['00000'])[0,0]
 lam,U=np.linalg.eigh(np.concatenate((M0[None],M.reshape(-1,25,25))))
 Z=U*U[:,0,None,:].conj()
 O=np.empty((len(tags),len(carriers),len(times),len(planes),25,5))
 D=np.empty((len(lam),25,len(times),len(carriers),len(planes)),complex)
 for j in range(len(lam)):
  l=.04*K*lam[j,:,None]+B
  alpha=a-l;beta=b-l
  p=alpha-1;q=beta*p-1;r=beta*q-p;s=alpha*r-q
  theta=np.arccos(np.clip(.5*(s+r),-1.,1.))
  J=(s-r)/2/np.where(theta>0,np.sin(theta),1)
  for i,t in enumerate(times):
   steps=round(5*d*t/4);assert steps*4==5*d*t
   F=np.cos(steps*theta)+J*np.sin(steps*theta)
   F=np.where(theta>0,F,1+steps*.5*(s-r))
   D[j,:,i]=(Z[j]@(F@weights.reshape(-1,m).T)).reshape(25,len(carriers),len(planes))
 z=np.exp(2j*np.pi*np.outer(np.arange(1,3),np.arange(5))/5)
 C=np.einsum('rjxtfw,jh->rftwxh',D[1:].reshape(len(tags),2,25,len(times),len(carriers),len(planes)),z)
 O=(2*C.real+D[0].real.transpose(2,1,3,0)[None,:,:,:,:,None])/5
 return O
if __name__=='__main__':
 out={d:transform(d).tolist() for d in (8,16,32,64,128)}
 Path('forecast.json').write_text(json.dumps(out))
