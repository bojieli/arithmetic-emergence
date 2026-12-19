"""Analytic continuum initial invariants, independent of trajectory results."""
import numpy as np
m=np.sqrt((2-2*np.cos(2*np.pi/5))/8);A=.009208151015845567;W=70
def integrals(v,method):
 G=1/np.sqrt(1-v*v)
 B=A/np.sqrt(G) if method=='amplitude' else A
 r=W/G**(1/3) if method=='isotropic' else W
 z=W/G if method=='axial' else r
 I=B**2*np.pi**1.5*r*r*z
 E=I*((2*m**2*G**2+1/r**2+(1+v*v)/(2*z*z))/4+B**2*(1-np.cos(4*np.pi/5))/256/2**1.5)
 P=v*I*(m*m*G**2+.5/z**2)/2
 S=G*m*I/2
 return E,P,S
E0,_,S0=integrals(0,'native')
print('rest E, S',E0,S0)
for v in [.2,.3]:
 G=1/np.sqrt(1-v*v)
 for case in ['native','amplitude','isotropic','axial']:
  E,P,S=integrals(v,case)
  print(v,case,'E,P',E,P,'v_com',P/E,'ppm relative E/gamma, rest mass and chirality integral',1e6*(E/E0/G-1),1e6*(np.sqrt(E**2-P**2)/E0-1),1e6*(S/S0-1))
C=A**2*np.pi**1.5*W**3*(m*m+1/(2*W**2))/2
for v in [.2,.3]:
 G=1/np.sqrt(1-v*v)
 E,P,S=integrals(v,'axial')
 np.testing.assert_allclose([G*(E-v*P),G*(P-v*E),E*E-P*P],[E0,v*(C-E0),E0*E0-v*v*(C-E0)**2],rtol=1e-14,atol=1e-14)
 print('axial rest frame E difference, residual momentum',v,G*(E-v*P)-E0,G*(P-v*E))
