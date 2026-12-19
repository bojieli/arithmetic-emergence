"""Spatial diagnostic using independently archived spherical R1121 quiet trajectories."""
from score import *
def radial(h):
 z=np.fromfile(f'../../round1121/plateau/data/f_{h}_0.05_0_0.bin',dtype=np.complex128)
 assert z.shape==(80101,)
 return z
def test(h,path):
 z=radial(h)[0:80001:10]
 q=wave(path/'rest')['q']
 np.testing.assert_allclose(q[0],z[0],atol=1e-15,rtol=0)
 err=q-z
 phase=-np.unwrap(np.angle(z))
 phase-=phase[0]
 delta=-np.unwrap(np.angle(q))-phase
 print(h,'relative complex RMS',np.linalg.norm(err)/np.linalg.norm(z),'max abs phase diff',max(abs(delta)))
 paired=read(path)
 nominal=inverse(*paired)
 radialage=inverse(phase,paired[1])
 print('calibration change',windows(tau+radialage-nominal))
 return delta
c=test(1,base)
if Path('compact/rest.npz').exists():
 f=test(.5,Path('compact'))
 print('apparent order of cylindrical vs spherical rest discrepancy',np.log2(np.linalg.norm(c)/np.linalg.norm(f)))
