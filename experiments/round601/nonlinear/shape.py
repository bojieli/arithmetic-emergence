from mat import *
a=625
for nw in [5]:
  M,C=make(nw)
  e,K=kernels(M)
  e[0]=0
  for rate in [8,16]:
    dt=1/rate
    om=2*np.arcsin(dt*np.sqrt(e)/2)/dt
    t=np.arange(800,0,-1)
    A=np.vstack([t,dt*np.sin(om[1:,None]*t)/np.sin(om[1:,None]*dt),np.cos(om[:,None]*t)])
    rhs=np.zeros(len(A))
    rhs[1]=625
    w=np.linalg.lstsq(A,rhs,rcond=None)[0]
    print('shape',rate,'cond',np.linalg.cond(A),'norm',np.linalg.norm(w),'max',abs(w).max(),'residual',abs(A@w-rhs).max())
    w.tofile('weights%d.bin'%rate)
