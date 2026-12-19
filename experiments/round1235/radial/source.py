from validate import *
from scipy.integrate import cumulative_simpson
def source(par,r,u,N):
 m,d,k,y,o,b,M2=par
 z,w=gl(N,0,32);z=np.r_[z,64-z];w=np.r_[w,w]
 x=c*u-96-z
 D,rho=pulse((z+96)/c,r,0)
 z0=1-abs(z/32-1)
 drho=(r-1)*np.sign(32-z)*30*(z0*(1-z0))**2*c/32
 f=o+c*k
 H=y*np.exp(1j*(k*x[:,None,None]-o*(u-128)-.5*D[:,None,None]*f*b[:,None]))
 return .5*m*m*w@(rho*drho*(abs(H.sum(axis=-1))**2@d))
if __name__=='__main__':
 z=np.genfromtxt('adapted_energy.csv',delimiter=',',names=True)
 out=[]
 for i in [0,1]:
  for r in [.8,1.25]:
   data=z[(z['i']==i)&(z['r']==r)&(z['n']==22)]
   par=kern(i,28);g=[source(par,r,u,14) for u in data['t'][::4]]
   e=cumulative_simpson(g,dx=1,initial=0)+data['total'][0]
   err=e-data['total'][::4]
   out.append(dict(i=i,r=r,maxerr=max(abs(err)),end=err[-1]))
 save('source',out)
