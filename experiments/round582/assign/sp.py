import numpy as np,os
from scipy.fft import dst
from concurrent.futures import ProcessPoolExecutor
def trial(job):
 N,h,dt,T=job
 name=f'sp_{N}_{h}_{dt}'
 r=np.arange(1,N)*h;k=np.pi*np.arange(1,N)/(N*h)
 fft=lambda u:dst(u,type=1,norm='ortho')
 kin=lambda u:fft(fft(u)*k**2)
 def pot(u):
  q=h*abs(u)**2
  return -2*(np.cumsum(q)/r+np.cumsum((q/r)[...,::-1])[...,::-1]-q/r)
 def norm(u):return np.sqrt(h*np.sum(abs(u)**2))
 def unit(u):return u/norm(u)
 # normalized imaginary time to sparse-free preconditioned gradient descent
 u=unit(r*np.exp(-.35*r));pre=1/(.4+k**2)
 for it in range(2000):
  V=pot(u);Hu=kin(u)+V*u;mu=h*(u@Hu)
  res=Hu-mu*u
  if norm(res)<2e-13:break
  u=unit(u-.9*fft(fft(res)*pre))
 threshold=norm(res)
 assert threshold<1e-9
 kin0=h*u@kin(u);pot0=h*(u*u@V)/2
 print(name,it,mu,kin0,pot0,threshold,flush=True)
 from scipy.interpolate import CubicSpline
 phi=CubicSpline(np.r_[0,r,N*h],np.r_[0,u,0])
 damp=0.2*np.maximum((r/(N*h)-.65)/.35,0)**4
 z=np.exp(-1j*dt*k**2)
 for e in [0,.02,-.02,.01,-.01]:
  psi=unit(phi((r*np.exp(-e)).clip(max=r[-1]))).astype(complex)
  E0=h*np.real(np.vdot(psi,kin(psi)+pot(psi)*psi/2))
  y=[]
  phase=np.exp(-.5*dt*(1j*pot(psi)+damp))
  for j in range(round(T/dt)+1):
   if j%round(1/dt)==0:
    center=(1.5*psi[0]-.3*psi[1]+psi[2]/30)/h
    y.append([center.real,center.imag,norm(psi)**2,h*np.dot(abs(psi[r<50])**2,np.ones((r<50).sum()))])
   psi=fft(z*fft(phase*psi))
   phase=np.exp(-.5*dt*(1j*pot(psi)+damp))
   psi*=phase
  np.savez_compressed(name+'_'+str(e)+'.npz',t=np.arange(len(y)),y=y,T0=kin0,V0=pot0,E0=E0,mu=mu)
  print(name,e,E0-(kin0+pot0),norm(psi),flush=True)
if __name__=='__main__':
 with ProcessPoolExecutor(3) as p:list(p.map(trial,[(1024,.25,.05,3500),(2048,.125,.025,3500),(2048,.25,.05,3500)]))
