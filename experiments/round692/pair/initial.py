from static import *
for tag,q in [('b',10.87868),('s',10.92607)]:
 d=np.load(f'{tag}_0.5_4_{q}.npz')
 w=d['w'];A=d['A'];r=d['r']
 u=np.arange(801)
 x=CubicSpline(np.r_[-r[:4][::-1],r],np.concatenate([A[:4][::-1],A]))(np.clip(u,0,399.75))
 x[:,0,:]-=1
 x[400:,0,:]=x[400,0,:]*400/u[400:,None]
 x[:,3:,:]*=np.cos(np.pi/2*np.clip((u-200)/80,0,1))[:,None,None]**2
 for eps in [.002,-.002]:
  X=np.empty((2,7,801))
  X[0,:5]=x[:,0,0];X[1,:5]=0
  X[0,5:]=x[:,0,1:].T;X[1,5:]=0
  for j in range(1,5):
    z=2*(x[:,2*j-1,0]+1j*x[:,2*j,0])*np.exp(4j*np.pi*j*np.arange(5)[:,None]/5)
    X[0,:5]+=z.real*(1+(eps if j==1 else 0))
    X[1,:5]+=j*w*z.imag*(1-(eps if j==1 else 0))
  (X*u).tofile(f'{tag}_{eps}.bin')
