from measure import *
print('tag R dt mean(P/E) mean(Pflux/E) mean(vflux) max |ΔP|/E mean |ΔP|/E')
for dt in [.04,.02]:
 for R0 in [28,36,42]:
  R=R0/c
  for tag in ['weak','mixed','pure']:
   file=f'{tag}_0.5_{dt}_720.npz'
   z=np.load(file)['z']
   r=.5*np.arange(z.shape[1])
   interp=CubicSpline(r,z,axis=1)
   ints=CubicSpline(r,z*r[:,None]**2,axis=1).integrate(0,R)
   E,_,_,P,Q=ints.T[:5]
   e,j,s,_,_,J,F,*_=interp(R).T
   t=np.arange(445,721)
   mask=(t>=480)&(t<=680)
   f=np.load('flux'+file)['z']
   Fgrid=CubicSpline(r,f,axis=1)(R)
   g=CubicSpline(np.arange(3601)*.2,np.r_[0,Fgrid]).antiderivative()
   impulse=-R**2*(g(t)-g(0))
   v=(impulse+(t-300)*R**2*j/3)/(E+R**3*s/3)
   err=abs(impulse-P)/E
   print(tag,R0,dt,*['%.9g'%x for x in [np.mean(y[mask]) for y in (P/E,impulse/E,v)]+[np.max(err[mask]),np.mean(err[mask])]])
