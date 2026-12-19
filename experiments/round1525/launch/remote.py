from pathlib import Path
import numpy as np,json,hashlib
def run(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(60001,5,389))
 v=(a[0,1::2,384:388]-a[0,2::2,384:388])/2
 assert np.array_equal(a[0,1:3,5:384],a[0,3:,5:384])
 assert np.max(abs(v[0]*[-1,1,-1,1]-v[1]))<1e-12
 return hashlib.sha256(a).hexdigest(),v[0,::2].tolist()
print(json.dumps({n:run(n) for n in names},allow_nan=False))
