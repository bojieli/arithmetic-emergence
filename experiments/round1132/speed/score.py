import numpy as np, sys
from pathlib import Path
from scipy.interpolate import PchipInterpolator
sys.path.insert(0,'../../round1114/transfer')
from receiver import fit,t
import receiver as rc
sys.path.insert(0,'../../round1140/wide')
from energy import energy
A=.009208151015845567
phi=(1+np.sqrt(5))/2
m=np.sqrt((2-2*np.cos(4*np.pi/5))/8)
def calc(name,W,rad=None):
 if rad is None:
  a=np.load(name+'-modes.npz')['nominal'];d=np.load(name+'.npz')
  v=d['params'][3]
  np.testing.assert_array_equal(a[:,:5],d['nominal'])
  G=1/np.sqrt(1-v*v)
  expected=np.pi**1.5*W**3*A**2/G*((2*m*m*G*G+1/W**2+(1+v*v)*G*G/(2*W**2))/4+A**2*(1-np.cos(8*np.pi/5))/256/2**1.5)
  e=np.load(name+'-aperture.npz')['E']
  print(name,'E0 numeric,analytic,ppm',d['total'],expected,1e6*(d['total']/expected-1),'late fractions 100,70,100/phi',np.median(e[:,60:],axis=1)/d['total'])
  exact=energy(v,h=d['params'][1],width=W)
  print('discrete expected, rel gap',exact,d['total']/exact-1)
  assert abs(d['total']/exact-1)<1e-10
 else:
  a=np.fromfile(rad).reshape(8001,10);G=1.
 assert a.shape==(8001,10) and np.isfinite(a).all()
 q=a[:,5]+1j*a[:,6];p=a[:,7]+1j*a[:,8]
 q1=a[:,0]+1j*a[:,1]
 q0=.5*A*np.exp(-50/W**2)*np.exp(1j*np.pi/7)
 np.testing.assert_allclose([q[0],p[0]],[q0,-1j*m*G*q0],rtol=1e-12)
 phase=-np.unwrap(np.angle(q));phase-=phase[0]
 J=-4*(q.conj()*p).imag/m/A**2/np.exp(-100/W**2)
 step=np.diff(phase);amp=abs(q)/abs(q[0]);rat=abs(q1)/abs(q)
 print(name,'min/max step',step.min(),step.max(),'min amp',amp[2000:].min(),'usable',step.min()>0 and step.max()<np.pi and amp[2000:].min()>=.05,'late amp CV',np.std(amp[6000:])/np.mean(amp[6000:]),'late vs early',np.median(amp[6000:])/np.median(amp[2000:4001]))
 print('late current median,hits,global minimum',np.median(J[6000::100]),sum(J[6000::100]>.1),min(J),'late q1/q2 median and max',np.median(rat[6000:]),max(rat[6000:]),'lab slope',fit(phase))
 return phase
def pair(r,z,v):
 s=rc.s=np.sqrt(1-v*v)
 tau=rc.tau=t*s
 windows=rc.windows
 print('slope ppm full, halves, age',*[1e6*(fit(z,i,j)/fit(r,i,j)/s-1) for i,j in [(2000,8000),(2000,5000),(5000,8000)]],1e6*(fit(z)/fit(np.interp(tau,t,r))-1))
 if min(np.diff(r))<=0:print('nonmonotonic reference');return
 a=PchipInterpolator(r,t,extrapolate=False)(z)
 if not np.isfinite(a[2000:]).all():print('out of range');return
 print('full inverse ppm',1e6*((a[-1]-a[2000])/(tau[-1]-tau[2000])-1),'worst 1000/3000',windows(a),windows(a,3000))
 return a
if __name__=='__main__':
 for ref,tag,W in [('1124/overtone','scaled',70/phi),('1128/width','wide',70.)]:
  r=calc('../../round'+ref+'/compact/rest',W)
  for v,source in [(.3,'../../round'+ref+'/compact/axial'),(.5,'compact/'+tag)]:pair(r,calc(source,W),v)
