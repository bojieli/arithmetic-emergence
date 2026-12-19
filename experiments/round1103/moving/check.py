from pathlib import Path
import numpy as np
from score import m,J0
def test(tag):
 a=np.load('compact/'+tag+'.npz')
 c=np.load('compact/'+tag+'-centroid.npz')
 T,h,dt,v,b=a['params']
 assert T==8000 and not a['edge'].any()
 assert all(np.isfinite(a[k]).all() for k in a.files)
 assert all(np.isfinite(c[k]).all() for k in c.files)
 assert (a['top']+1e-10>=a['energies'][:,1]).all()
 assert (np.diff(a['energies'],axis=1)>0).all()
 assert a['energies'][:,2].max()<a['total']*1.001
 q,p=a['nominal'][:,:2],a['nominal'][:,2:4]
 spin=4*b*(q[:,1]*p[:,0]-q[:,0]*p[:,1])/m/J0
 t=np.arange(8001)
 print(tag,'max abs peak offsets full, t>=2000, t>=6000',*[round(max(abs((a['peak']-t*v)[k:])),8) for k in [0,2000,6000]],'max centroid offset',max(abs(c['center']-t*v)),'median E100 and late J/J0 hit count',np.median(a['energies'][60:,1])/a['total'],(spin[6000::100]>.1).sum())
for plan in ['plan','extra','follow','more']:
 for s in Path(plan).read_text().splitlines():
  tag=s.split()[1]
  if Path('compact/'+tag+'.npz').exists():test(tag)
