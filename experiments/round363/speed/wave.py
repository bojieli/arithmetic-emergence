from speed import *
from scipy.stats import qmc
def line(law,N):
 x=np.arange(N);x[x>=N//2]-=N
 p=np.fft.fftfreq(N)*2*pi
 k,v=peak(law)
 h,d=symbol(law,p)
 om=np.sqrt(h);s=np.divide(abs(d),2*om,out=np.ones_like(d),where=(h>0))
 bounds=np.array([1.02,1.25,v-.05,v+.05])
 out=[]
 for mode in ('point','smooth','carrier'):
  if mode=='point':A=np.ones(N)
  elif mode=='smooth':A=np.fft.fft(np.exp(-.25*(x/16)**2))
  else:A=np.fft.fft(np.exp(-.25*(x/64)**2)*np.cos(k*x))
  def score(q,s):
   b=abs(q)**2;b/=b.sum()
   return np.array([np.sqrt(b@(s*s))]+[b[s>t].sum() for t in bounds])
  ref=score(A,s)
  out.append(ref)
  if N==2**18:print(law,mode,'limit',*ref)
  for t in [256,1024,4096,8192]:
   u=np.fft.ifft(A*np.cos(om*t))
   res=score(u,np.abs(x)/t)
   out.append(res)
   if N==2**18:print(law,mode,t,*res)
 return np.array(out)
def speed3(law,u):
 h,d=symbol(law,u)
 s=np.linalg.norm(d,axis=1)/(2*np.sqrt(h.sum(axis=1)))
 return [s.max(),np.sqrt(np.mean(s*s)),*(np.mean(s>cut)for cut in [1.,1.02,1.25,1.5])]
def charged(law,r,X):
 p=X[:,0]/5;z=X[:,1]/5;w=X[:,2]
 U=np.roll(np.eye(5),-1,axis=0)
 A=np.zeros((len(X),5,5),complex);B=np.zeros_like(A)
 for j,a in weights(law).items():
  V=np.exp(1j*j*p)[:,None,None]*np.linalg.matrix_power(U,j)
  A+=float(a)*(2*np.eye(5)-V-V.conj().transpose(0,2,1))
  B-=1j*j*float(a)*(V-V.conj().transpose(0,2,1))
 h,k=symbol(law,z[:,None]+2*pi*r*np.arange(5)/5)
 A+=np.eye(5)*h[:,None,:]
 H,v=np.linalg.eigh(A)
 K,D=symbol(law,w)
 gap=np.min(np.diff(H,axis=1))
 H+=K[:,None]
 dx=np.sum(v.conj()*(B@v),axis=1).real
 dy=np.sum(abs(v)**2*k[:,:,None],axis=1)
 s=np.sqrt((dx**2+dy**2+D[:,None]**2)/(4*H))
 print(law,'charged',r,'minGap',gap,'maxima',*s.max(axis=0),'sampleFractionAbove1.02',np.mean(s>1.02))
 assert s.max()<peak(law)[1]+1.e-10
if __name__=='__main__':
 for law in laws:
  print('period comparison',law,np.max(abs(line(law,2**17)-line(law,2**18))))
  for bits in (17,20):
   angles=qmc.Sobol(d=3,scramble=True,seed=771+bits).random_base2(bits)*pi
   print(law,'3D',bits,*speed3(law,angles))
  X=(qmc.Sobol(d=3,scramble=True,seed=444).random_base2(15)-.5)*2*pi
  for r in (1,2):charged(law,r,X)
