from sp import *
import inspect
s=inspect.getsource(trial).split(' for e in [0')[0]
s=s.replace('def trial(job):','def build(job):')
s+="""
 d=np.exp(np.linspace(-.22,.22,111))[:,None]
 U=phi(np.minimum(N*h,r[None,:]/d))/np.sqrt(d)
 U/=np.sqrt(h*np.sum(U**2,axis=1))[:,None]
 U=U.astype(complex)
 def field(psi):
  q=h*abs(psi)**2
  V=-2*(np.cumsum(q,axis=-1)/r+np.cumsum((q/r)[:,::-1],axis=-1)[:,::-1]-q/r)
  return np.exp(-.5*dt*(1j*V+damp))
 phase=field(U)
 Y=[]
 for j in range(round(T/dt)+1):
  if j%2==0:
   center=(1.5*U[:,0]-.3*U[:,1]+U[:,2]/30)/h
   Y.append(center.copy())
  U=fft(z*fft(phase*U))
  phase=field(U)
  U*=phase
 np.savez_compressed('kernel.npz',log=np.log(d.ravel()),t=np.arange(len(Y))*2*dt,p=np.unwrap(np.angle(np.array(Y)),axis=0),mu=mu)
"""
exec(s)
if __name__=='__main__':build((512,.25,.05,200))
