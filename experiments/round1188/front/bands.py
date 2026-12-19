import numpy as np
from scipy.optimize import minimize_scalar
B=.95;c=B**.5
D=np.zeros((250,125))
for i in range(125):
 x,y,z=i//25,i//5%5,i%5
 for l,j in enumerate([25*((x+1)%5)+5*y+z,25*x+5*((y+1)%5)+(z+x)%5]):
  D[i+l*125,i]=-1
  D[i+l*125,j]=1
mus=np.unique(np.round(np.linalg.eigvalsh(D.T@D/8),13))
def freq(k,r,a,sign):
 d=2*np.sin(k/2)
 # Singular values using trace and determinant
 return .5*(np.hypot(c*d+r,np.sqrt(a)*d)+sign*np.hypot(c*d-r,np.sqrt(a)*d))
def speed(k,r,a,sign):
 d=2*np.sin(k/2)
 def f(b):return (c*(c*d+b)+a*d)/np.hypot(c*d+b,np.sqrt(a)*d)
 return .5*np.cos(k/2)*(f(r)+sign*f(-r))
def peak(r,a,sign):
 k=np.linspace(0,np.pi,10001); j=np.argmax(speed(k,r,a,sign))
 x=minimize_scalar(lambda t:-speed(t,r,a,sign),bounds=(k[max(0,j-1)],k[min(len(k)-1,j+1)]),method='bounded',options={'xatol':1e-13})
 return x.x,-x.fun
if __name__=='__main__':
 print('mus',mus,'c',c)
 for r in [.01,.05,.1,.25,.5,1,2,4,8]:
  for m in mus[1:]:
   a=m*.25
   print(r,m,*peak(r,a,1),*peak(r,a,-1))
