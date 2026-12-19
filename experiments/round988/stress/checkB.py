from tail import *
from numpy.polynomial.legendre import leggauss
def end(tag,T,R=300,n=24,shell=None):
 q=np.load(shell or f'../../round983/energy/charge{tag}_0.5_0.04.npz')['q'][:,(R-150)//50]
 v=np.arange(len(q))*.2-R
 g=CubicSpline(v,q)(v,1)
 A=1/(T-v)
 W=np.array([150,300,450,600])[:,None]
 low=np.maximum(225,v)
 dx=np.maximum(0,225+W-low)
 total=0
 for m,b in zip(*leggauss(n)):
  u=low+.5*(1+m)*dx
  x=(u-225)/W
  p=60*(1-6*x+6*x*x)/W**3
  w=u-v;d=q-w*g
  z=2*w*(d*d*A-w*q*d*A*A+w*w*q*q*A**3/3)-w*w*(d*d*A*A/2-2*w*q*d*A**3/3+w*w*q*q*A**4/4)
  total+=simpson(z*dx*b*p/8,x=v,axis=1)
 return total
if __name__=='__main__':
 for file in sorted(Path('.').glob('B*.npy')):
  tag=file.name[1:].split('_')[0]
  a=np.load(file);en=launchenergy(tag,.2)
  ref=np.load(file.name[1:])
  print(file)
  for T in [1000,1200,1600]:
   def integrate(x):
    return simpson(np.concatenate([np.zeros_like(x[:1]),x[:round(T/.4)]]),dx=.4,axis=0).T
   i,e,s,*_=integrate(ref)
   b,m=integrate(a)[:2]
   Y=end(tag,T);Z=tail(tag,T)[0]
   print(T,'tail',Y,'B-S ppm',(b+Y-s-Z)*1e6/en,'closure ppm',(b+Y+i-en)*1e6/en)
