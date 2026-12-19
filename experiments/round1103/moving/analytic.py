"""Compare numerical initial energy with analytic integral in speed-one coordinates."""
import numpy as np
from pathlib import Path
from score import m,J0
def check(tag):
 x=np.load('compact/'+tag+'.npz')
 T,h,dt,v,b=x['params']
 theta=2*np.pi/5
 W=70
 A=.009208151015845567
 gamma=(1-v*v)**-.5
 if tag.endswith('match'):A/=np.sqrt(gamma)
 base=A**2*(np.pi*W**2)**1.5
 E=base*.25*(2*m*m*gamma**2+(3+v*v)/(2*W*W))
 if not tag.startswith('free'):E+=base*A**2/2**1.5*(1-np.cos(2*theta))/256
 q=A/2*np.exp(-50/W**2)
 h0=x['nominal'][0]
 np.testing.assert_allclose(h0,[q,0,0,-b*m*gamma*q,0],atol=1e-14)
 err=float(x['total']/E-1)*1e6
 assert abs(err)<25
 print(tag,'analytic E',E,'numerical E',float(x['total']),'ppm error',err)
for f in sorted(Path('compact').glob('*.npz')):
 if '-' not in f.name:check(f.stem)
