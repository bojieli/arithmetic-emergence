from pathlib import Path
import sys,numpy as np
sys.path.insert(0,'../../round1140/wide')
from energy import energy
assert Path('overtone.cu').read_bytes()==Path('../../round1128/width/overtone.cu').read_bytes().replace(b'7600000000L',b'23000000000L')
print('CUDA source identical except guard')
for tag,v in [('rest',0.),('axial',.3)]:
 e=np.load(tag+'-interim.npz')
 ref=energy(v,h=.5)
 print(tag,'discrete E0 expected actual relative error',ref,float(e['E0']),float(e['E0']/ref-1))
 assert abs(e['E0']/ref-1)<1e-10
 if 'final' in sys.argv:
  f=np.load('compact/'+tag+'.npz')
  ea=np.load('compact/'+tag+'-aperture.npz')
  assert e['fractions'].shape==(9,81)
  np.testing.assert_allclose(e['fractions'][:3],ea['E']/f['total'],atol=1e-12)
  np.testing.assert_allclose(e['fractions'][[6,0,8]].T,f['energies']/f['total'],atol=1e-12)
  assert np.array_equal(f['params'],[8000,.5,.05,v,1])
  assert f['total']==e['E0']
  lines=Path(tag+'.log').read_text().splitlines()
  assert [line for line in lines if line.startswith('t=')]==['t='+str(k) for k in range(0,8001,100)]
  print('verified all 81 energy archives and inline geometry')
