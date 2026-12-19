from pathlib import Path
import numpy as np
paths=sorted(Path('checked').glob('*'))
print('name max_allppm endppm median_lateppm early_lateppm local_min local_max secondary_peak torque_error')
def calc(f):
 x=np.loadtxt(f)
 assert x.shape==(8001,6)
 t,j,l,s,b,w=x.T
 assert np.array_equal(t,np.arange(8001))
 err=max(abs(j-b))
 assert err<1e-9
 if Path('data',f.name).exists():
  y=np.loadtxt(Path('data',f.name))
  np.testing.assert_allclose(y[:,[1,2,5]],x[:,[1,2,5]],rtol=0,atol=2e-10)
  np.testing.assert_allclose(y[:,4]*float(f.name.split('_')[3]),b,rtol=0,atol=1e-9)
 print(f.name,*[float(q) for q in [1e6*w[-1],1e6*j[-1],1e6*np.median(j[6000:]),1e6*(np.mean(j[6000:])-np.mean(j[:2000])),min(l[2000:]),max(l[2000:]),max(abs(s)),err]])
for f in paths:
 if sum(1 for row in f.open())==8001:calc(f)
assert len(paths)==20 and all(sum(1 for row in f.open())==8001 for f in paths)
