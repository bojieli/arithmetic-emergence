exec(open('sp.py').read().split('def trial')[0])
import scipy.linalg as la
from scipy.interpolate import CubicSpline
def project(N,h):
 r=np.arange(1,N)*h;k=np.pi*np.arange(1,N)/(N*h)
 fft=lambda u:dst(u,type=1,norm='ortho')
 kin=lambda u:fft(fft(u)*k**2)
 def pot(u):
  q=h*abs(u)**2
  return -2*(np.cumsum(q)/r+np.cumsum((q/r)[...,::-1])[...,::-1]-q/r)
 norm=lambda u:np.sqrt(h*np.sum(abs(u)**2))
 unit=lambda u:u/norm(u)
 u=unit(r*np.exp(-.35*r));pre=1/(.4+k**2)
 for it in range(2000):
  V=pot(u);Hu=kin(u)+V*u;mu=h*(u@Hu)
  res=Hu-mu*u
  if norm(res)<2e-13:break
  u=unit(u-.9*fft(fft(res)*pre))
 D=-.5*u-r*CubicSpline(np.r_[0,r,N*h],np.r_[0,u,0])(r,1)
 T=h*(u@kin(u))
 L=kin(np.eye(N-1))+np.diag(V-mu)
 P=L-4*h*u[:,None]*u[None,:]/np.maximum(r[:,None],r)
 vals,evecs=la.eigh(L,driver='evd')
 assert abs(vals[0])<1.e-9
 b=evecs[:,1:]*np.sqrt(vals[1:])
 C=b.T@P@b
 omega,z=la.eigh(C,driver='evd')
 omega=np.sqrt(omega)
 x=z.T@((evecs[:,1:].T@D)/np.sqrt(vals[1:]))
 energy=h*(omega*x)**2
 cont=omega>-mu
 loss=(energy[cont]/omega[cont]).sum()
 pred=2*energy[~cont].sum()-2*mu*loss
 print(N,h,'T',T,'mu',mu,'omega0',omega[0],'period',2*np.pi/omega[0],'E/T',energy.sum()/T,'fraction0',energy[0]/energy.sum(),'radiation',energy[cont].sum()/energy.sum(),'loss',loss,'C/E',pred/energy.sum(),flush=True)
if __name__=="__main__":
 for N,h in [(512,.25),(1024,.25),(2048,.25),(1024,.125),(2048,.125),(1536,.0625)]:project(N,h)
