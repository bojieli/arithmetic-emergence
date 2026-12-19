from validate import *
# Uniform pointwise bound for the energy vector in detector coordinates.
def bound(i,r):
 m=masses[i]
 K=.2;om=np.hypot(m,c*K);a=abs(r-1)
 S=max(1,r);L=min(1,r)
 b=max(abs(1-r*r),0)/(1+r*r)
 D=1+b
 dr=c*a*1.875/32
 ddr=c*c*a*(10/np.sqrt(3))/32**2
 ddx=4*S*D*dr/(1+L*L)**2
 # H = m²/(omega-c kx) ≤ omega+c |k|
 H=om+c*K
 U=.5*abs(1-r*r)*H
 dU=S*dr*D*H
 ddU=((dr*dr+S*ddr)*D*D+S*dr*ddx)*H
 P=om-m+c*K*b+D*U
 dP=(c*K+U)*ddx+D*dU
 Z=np.linalg.norm([om+U,c*K+U,m*S])
 dZ=np.linalg.norm([dU,dU,m*dr*D])
 ddZ=np.linalg.norm([ddU,ddU,m*(ddr*D*D+dr*ddx)])
 # scalar Fourier amplitude L1 by Cauchy
 A=np.sqrt(2/np.pi*K**3/3)/m
 local=24**3/6*A**2*2*((dZ+Z*P)**2+Z*(ddZ+2*dZ*P+Z*(P**2+dP)))
 # total source derivative in lab coordinates by energy bound
 B=2*dr/L
 Emax=1.23*np.exp(B*.125)
 total=Emax*2*((dr**2+S*ddr)/(L*L)+m*S*dr/L)
 return local,total,.0625**2/8*(local+.5*total)
for i in range(2):
 for r in [.8,1.25]:print(i,r,bound(i,r))
