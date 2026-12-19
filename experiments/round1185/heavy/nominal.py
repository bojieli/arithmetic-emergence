from importlib.util import spec_from_file_location,module_from_spec
spec=spec_from_file_location("energy1140","../../round1140/wide/energy.py")
ener=module_from_spec(spec);spec.loader.exec_module(ener);energy=ener.energy
import numpy as np,sys
sys.path.insert(0,'../../round1136/convergence')
from orders import obs,calc,rc
from score import A,m,fit
v=1/np.sqrt(5.)
rest=calc('../../round1148/space/compact/rest',70.)
d=np.load('compact/heavy.npz')
n=np.load('compact/heavy-modes.npz')['nominal']
q=n[:,5]+1j*n[:,6];p=n[:,7]+1j*n[:,8]
q0=A/2*np.exp(-50/70**2+1j*np.pi/7)
np.testing.assert_allclose([q[0],p[0]],[q0,-1j*m*np.sqrt(1.25)*q0],rtol=1e-11)
assert abs(d['total']/energy(v,h=2/3)-1)<1e-10
print('E0 observed and stencil sum',d['total'],energy(v,h=2/3))
E=np.load('compact/heavy-corrected.npz')['E100']
F=np.load('compact/heavy-aperture.npz')['E']
print('late corrected, nearest-node 100/70/100φ⁻¹, optimized',np.median(E[60:])/d['total'],np.median(F[:,60:],axis=1)/d['total'],np.median(d['top'][60:])/d['total'])
print('edge count',np.sum(d['edge']))
J=-np.imag(q.conj()*p)/m/abs(q0)**2
phase=-np.unwrap(np.angle(q));phase-=phase[0]
print('phase min/max step, min amplitude ratio, J hits and median',np.diff(phase).min(),np.diff(phase).max(),min(abs(q[2000:]))/abs(q0),sum(J[6000::100]>.1),np.median(J[6000::100]))
c=np.load('compact/heavy-centroid.npz')
for tag,y in [('intensity',c['center']),('E150',c['energy']),('peak',d['peak']),('E100max',d['zmax'])]:
 t=np.linspace(0,8000,len(y));mask=t>=2000
 print(tag,'slope, max abs nominal offset, last offset',np.polyfit(t[mask],y[mask],1)[0],max(abs((y-t*v)[mask])),(y-t*v)[-1])
obs(rest,phase,v)
