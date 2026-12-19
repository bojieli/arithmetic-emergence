"""Synthetic smoke test of both five-field and ten-field formats without GPU data."""
from pathlib import Path
import tempfile,os
import numpy as np
from reduce import reduce
import subprocess,sys
with tempfile.TemporaryDirectory(dir='.') as dest:
 root=Path.cwd()
 os.chdir(dest)
 Path('compact').mkdir(exist_ok=True)
 for n in [5,10]:
  z=np.arange(-360,361)
  r=np.arange(161)
  density=np.exp(-(r[:,None]**2+z[None,:]**2)/70**2)
  nw=np.arange(-240,241)
  rec=np.zeros((101,len(nw),n))
  v=.2;t=np.arange(101);shift=t*v-np.floor(.5+t*v)
  rec[:,:,0]=np.exp(-((nw[None,:]-shift[:,None])/70)**2)
  if n==10:rec[:,:,5]=1.7*rec[:,:,0]
  name='smoke'+str(n)
  with open(name+'.bin','wb') as f:
   np.array([1.]).tofile(f)
   np.tile(density,(2,1,1)).tofile(f)
   rec.tofile(f)
  line='1 '+name+' 100 1 .1 .2 1 0 0'
  reduce(line)
  Path('plan').write_text(line+'\n')
  subprocess.run([sys.executable,str(root/'centroid.py'),'plan'],check=True)
  data=np.load('compact/'+name+'.npz')
  np.testing.assert_allclose(data['nominal'][:,0],1,rtol=0,atol=2e-13)
  if n==10:
   out=np.load('compact/'+name+'-modes.npz')
   np.testing.assert_allclose(out['nominal'][:,5],1.7,rtol=0,atol=2e-13)
   np.testing.assert_array_equal(out['nominal'][:,:5],data['nominal'])
  assert data['nominal'].shape==(101,5)
  print(n,'columns passed')
 os.chdir(root)
