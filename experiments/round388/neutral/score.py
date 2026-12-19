from pathlib import Path
import numpy as np,sys
print('name end peakNested peakRotation peakMomentum peakTranslation peakEnergy peakMean peakBoundary peakTail minQ')
for f in sorted(Path('.').glob('*.dat')):
 z=np.loadtxt(f)
 if z.ndim!=2 or z.shape!=(7,14):
    print(f.stem,'pending')
    continue
 assert (z[:,3]==[0,2,4,8,16,32,64]).all() and z[:,10].max()<1e-10
 assert len([l for l in f.read_text().splitlines() if l.startswith('# derivative')])==2
 assert np.isfinite(z).all()
 if f.name in ('m0_0.dat','m0_1.dat','zero.dat'):
    seed=int(z[0,1])
    ref=np.loadtxt(Path(sys.argv[1])/f'neutral_{seed}10_1.out')
    np.testing.assert_allclose(z[:,[4,5,6,7,8,9,10,11,12]],ref[:,[5,6,7,8,9,14,11,12,15]],atol=1e-10,rtol=2e-6)
 print(f.stem,z[-1,3],*('%.6g'%a for a in [*abs(z[:,4:12]).max(0),z[:,12].min()]))
