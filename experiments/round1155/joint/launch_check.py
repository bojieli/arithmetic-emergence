"""CPU reference using exact 5-cycle Fourier identities and 4th order gradients."""
import numpy as np
from pathlib import Path
h=.5;m=np.sqrt((2-2*np.cos(2*np.pi/5))/8)
for name,v in [('rest',0),('axial',.3)]:
 f=Path(name+'.bin')
 if not f.exists(): f=f.with_suffix('.tmp')
 E=np.fromfile(f,dtype='f8',count=1+321*1441)
 G=1/np.sqrt(1-v*v)
 w=G*m;k=w*v
 Z=70/G
 def amplitude(r,z):return .009208151015845567*np.exp(-.5*((r/70)**2+(z/Z)**2)+1j*k*z)
 def D(f,x):return (8*(f(x+h)-f(x-h))+f(x-2*h)-f(x+2*h))/(12*h)
 def density(r,z):
  x=amplitude(r,z)
  dz=D(lambda p:amplitude(r,p),z);dr=D(lambda p:amplitude(p,z),r)
  vel=x*(-1j*w+v*z/Z**2)
  m2=(2-2*np.cos(4*np.pi/5))/8
  # averaged kinetic + gradient and X^2 K X^2/8
  return .25*(abs(vel)**2+abs(dz)**2+abs(dr)**2+m*m*abs(x)**2)+m2*abs(x)**4/64
 r=h*np.arange(321)[:,None];z=h*np.arange(-720,721)[None,:]
 field=density(r,z);observed=E[1:].reshape(field.shape)
 print(name,'relative energy map max error',abs(field-observed).max()/field.max())
 np.testing.assert_allclose(field,observed,atol=1e-16,rtol=1e-12)
 total=0
 z=h*np.arange(-1120,1121)[None,:]
 for i in range(0,1120,80):
  r=h*np.arange(i,i+80)[:,None]
  total+=2*np.pi*h*h*np.sum(np.maximum(r,h/8)*density(r,z))
 print(name,'total',total,'observed',E[0],'relative difference',total/E[0]-1)
 np.testing.assert_allclose(E[0],total,atol=1e-9,rtol=0)
