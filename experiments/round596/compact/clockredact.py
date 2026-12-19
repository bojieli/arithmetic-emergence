from scipy.interpolate import CubicSpline
import json
import numpy as np,hashlib,io,zipfile
from pathlib import Path
def assemble(root):
 cases=json.loads(Path('clock.json').read_text())['cases']
 def obs(j):
    t=cases[j]['start']-400
    return CubicSpline(np.arange(500),np.load(root/f'spatial_case{j}.npz')["raw"][:500])(t+np.arange(361)*cases[j]["step"])*cases[j]['gain']
 raw=np.stack([obs(j) for j in range(5)],axis=3)
 assert raw.shape==(361,2,2,5) and np.isfinite(raw).all()
 return np.ascontiguousarray(raw,dtype='<f8')
if __name__=='__main__':
 raw=assemble(Path('.'))
 b=io.BytesIO()
 np.save(b,raw,allow_pickle=False)
 with zipfile.ZipFile('fraction.npz','w') as z:
    z.writestr(zipfile.ZipInfo('raw.npy',date_time=(1980,1,1,0,0,0)),b.getvalue(),compress_type=zipfile.ZIP_STORED)
 print(hashlib.sha256(Path('fraction.npz').read_bytes()).hexdigest())
