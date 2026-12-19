import numpy as np,json,hashlib
from pathlib import Path
def run(name):
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(9601,5,388))
 data=json.loads(Path(name).read_text())['rows']
 b=np.memmap(Path('../ae1356')/Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=a.shape)
 assert hashlib.sha256(b).hexdigest()==json.loads((Path('../ae1356')/name).read_text())['sha256']
 rows=[]
 for i,r in enumerate(data[::2]):
  y=a[:,i,2]
  E=a[0,i,1]
  assert abs(y.min()/E-r['retention'])<1e-10
  j=int(b[:,i,2].argmin())
  rows.append(dict(h=r['h'],dt=r['dt'],seed=r['seed'],contrast=r['contrast'],total=a[0,i,0],E=E,M=y.min(),start=y[0],time=int(y.argmin())*.5,same=y[j]))
 return hashlib.sha256(a).hexdigest(),rows
print(json.dumps({n:run(n) for n in names},allow_nan=False))
