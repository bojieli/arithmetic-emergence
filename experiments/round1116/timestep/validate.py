import sys
sys.path.insert(0,"../../round1109/isolation")
from receiver import *
for name in ["fullrest","axial"]:
 a=wave(local/name);T,h,dt,v,b=a['params'];N=a['nominal']
 assert not a['edge'].any() and N.shape==(8001,5) and np.isfinite(N).all()
 assert min(np.diff(a['phase']))>0
 print(name,'max phase step',max(np.diff(a['phase'])),'maximum shift of energy center relative to nominal',max(abs(a['zmax']-v*t[::100])))
 full=np.load(local/(name+'-modes.npz'))['nominal']
 assert full.shape==(8001,10) and np.isfinite(full).all()
 np.testing.assert_array_equal(N,full[:,:5])
 q2=full[:,5]+1j*full[:,6];p2=full[:,7]+1j*full[:,8]
 p=N[:,2]+1j*N[:,3]
 F=np.stack([a['mean'],a['q'],q2],axis=1)
 V=np.stack([full[:,9],p,p2],axis=1)
 x=np.fft.irfft(F,n=5,axis=1,norm='forward')
 vel=np.fft.irfft(V,n=5,axis=1,norm='forward')
 th=2*np.pi*np.arange(5)/5
 A=.009208151015845567*((1-v*v)**.25 if name=="matched" else 1.)*np.exp(-.5*(10/70)**2)
 np.testing.assert_allclose(x[0],A*np.cos(th),atol=1.e-14,rtol=0)
 np.testing.assert_allclose(vel[0],m*A*np.sin(th)/np.sqrt(1-v*v),atol=1.e-14,rtol=0)
 rho=np.sqrt(((x+1)**2).mean(1))
 rho1=np.sqrt((1+a['mean'])**2+2*abs(a['q'])**2)
 np.testing.assert_allclose(rho**2,rho1**2+2*abs(q2)**2,rtol=0,atol=2e-15)
 print('max q2, max rho omission, min rho',max(abs(q2)),max(abs(rho-rho1)),rho.min())
ref=np.load('../../round1109/isolation/compact/fullrest.npz')
print('rest sensor timestep change max',np.max(abs(wave(local/'fullrest')['nominal']-ref['nominal'])))
