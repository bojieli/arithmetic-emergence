from solve import *
import csv
x,z=np.divmod(np.arange(25),5)
J=np.arange(25)
mx=np.eye(25)[((x+1)%5)*5+z]
my=np.eye(25)[5*x+(x+z)%5]
M=(4*np.eye(25)-mx-my-mx.T-my.T)/8
F=np.array([np.exp(2j*np.pi*x/5),v[x]*np.exp(2j*np.pi*z/5)])
assert np.max(abs(F@M-m2[:,None]*F))<1e-14
assert np.max(abs(F@F.T))<1e-13
def save(name,rows):
 with open(name+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
def field(sol,scale,h=.125):
 L,e,w=dim(sol)
 w=np.sqrt(m2-scale**2*(m2-w*w))
 L/=scale
 e*=scale**2
 r=np.arange(round(312/h)+1)*h/scale
 y=sol.sol(np.minimum(r/L,sol.x[-1]))
 f=profile(sol,r*scale)*scale**2
 dy=(y[3:6]*np.array([e,e,e*.5])[:,None]-f)/np.where(r>0,r,1.)
 dy[:,0]=0
 dy[:2,r>L*sol.x[-1]]=0
 return r,w,f,dy
def energy(sol,scale):
 r,w,f,g=field(sol,scale)
 rr=r*r;R=24
 a,b,u=f
 f0=f[:2].T;g0=g[:2].T
 q=1-u[:,None]+f0@F.real
 p=(f0*w)@F.imag
 mgrad=.5*B*g[2]**2
 cgrad=.25*B*(g0*g0).sum(axis=1)
 q2=q*q
 pot=(q2*(q2@M)).mean(axis=1)/8
 kin=.5*(p*p).mean(axis=1)
 lead=.5*f0*f0@m2
 def integ(v):return simpson(rr*v,x=r)
 def inside(v):
  idx=np.searchsorted(r,R)
  fine=np.r_[r[:idx],R]
  return simpson(np.interp(fine,r,rr*v),x=fine)
 tail=.5*B*(u[-1]*r[-1])**2/r[-1]
 neutral=integ(mgrad)+tail
 non=integ(kin+pot+cgrad)
 total=neutral+non
 source=integ(lead*u)
 return dict(scale=scale,A=a[0],A1=b[0],U=u[0],omega=w[0],omega1=w[1],charge=non,energy=total,neutral=neutral,charged_grad=integ(cgrad),source=source,virial=2*integ(cgrad)-neutral,norm0=integ(a*a),norm1=integ(b*b),C=r[-1]*u[-1],frac24=inside(lead)/integ(lead),frac_non=inside(kin+pot+cgrad)/non,frac_all=inside(kin+pot+cgrad+mgrad)/total)
if __name__=='__main__':
 sol=solve()
 rows=[energy(sol,s) for s in [1,.875,.75,.625,.5,.375,.25]]
 save('launch',rows)
 check=[]
 r=np.arange(0,201,.125)
 for l,tol in [(28,2e-8),(36,2e-9),(48,3e-10)]:
  z0=solve(l,tol)
  L,eps,w=dim(z0)
  check.append(dict(outer=l,tol=tol,knots=z0.x.size,res=z0.rms_residuals.max(),error=abs(profile(z0,r)-profile(sol,r)).max(),L=L,eps=eps,omega=w[0],omega1=w[1],lam=z0.p[0]))
 save('mesh',check)
