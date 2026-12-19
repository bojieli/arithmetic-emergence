from shell import *
from scipy.integrate import solve_ivp
from scipy.special import roots_genlaguerre, hyp0f1
def test(d,e=.2):
 phase=np.arange(256)*2*pi/256
 def rhs(_,y):
  u,v=y
  return v,(1-e**2)/(4*u**3)-u/4
 sol=solve_ivp(rhs,[0,2*pi],[sqrt(1+e),0],method='DOP853',t_eval=phase,atol=2e-14,rtol=2e-13)
 u,v=sol.y
 err_width=np.max(abs(u**2-(1+e*np.cos(phase))))
 # Kinetic flow, amplitude-gradient and trap contributions in units D m Ω² R²/4
 energy=2*v*v+(1-e**2)/(2*u*u)+u*u/2
 err_energy=max(abs(energy-1))
 print('D widthError energyError',d,err_width,err_energy)
 assert err_width<2e-11 and err_energy<2e-11
 zz,ww=roots_genlaguerre(96,d/2-1)
 ww=ww/gamma(d/2)
 error=0.
 for R in (8.,16.):
  for x in [0.,.0001,.025,.3]:
   def transform(q,radial):
    # z=q r²/(2a²), angular average evaluated at actual radius
    return (hyp0f1(d/2,-x*u[:,None]**2*zz[None,:]/(2*q))*(ww*radial)[None,:]).sum(axis=1)
   rho=transform(1,1.)
   tot=energy*transform(1,2*zz/d)
   mono=.5*(u*u-1)*rho
   power=lambda q: (8/(R*u))**(d*(q-1))*transform(q,1.)/q**(1+d/2)
   y2,y5=power(2),power(5)
   if x==0:
    print('D R chargeDrift integratedEnergyDrift',d,R,np.ptp(rho),np.ptp(tot))
   mats=np.array([mono,rho,tot,transform(2,1.),y2,y5,rho+y2,rho+y5,rho-y5])
   for j in (1,2):
    val=4/e*np.mean(mats*np.cos(j*phase)[None,:],axis=1)
    ref=currents(d,R,np.array([x]),e,j)[1:,0]
    error=max(error,np.max(abs(val-ref)))
 print('D radial harmonic absolute error',d,error)
 assert error<1e-9
 # Boundary of point coupling, attenuation rate comparison
 V=axes(d,10)
 for k in (3,12,18):
  om=2.**(-k)
  r,w=shell(d,V,om)
  for broad in (0,1):
   R=8*(sqrt(.125/om) if broad else 1)
   curr=currents(d,R,(r*R)**2,0)
   eta=(w*curr**2).mean(axis=1)
   print('D k broad ratePerGSquared mono density plus5',d,k,broad,*(eta[[1,2,8]]*np.sin(om)/(2*d)))
for d in range(2,6):test(d)
