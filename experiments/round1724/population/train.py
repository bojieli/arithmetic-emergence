import numpy as np,base64,json,subprocess,concurrent.futures,zlib
from pathlib import Path
base=Path('../../round1722/frozen')
code=(base/'remote.py').read_text().split('def sample')[0]+'''
import zlib,base64
a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=(38401,5,388))
rows=json.loads(Path(name).read_text())['rows']
out=[]
for site in ['core','sensor']:
 g=features(a,rows,site,.5,count)
 assert all(r[-1] for r in g)
 out.append([np.column_stack([y,f.reshape(len(t),8),t]) for y,f,t,ok in g])
print(hashlib.sha256(a).hexdigest())
print(base64.b64encode(zlib.compress(np.array(out,dtype='<f8').tobytes(),1)).decode())
'''
def get(seed):
 f,=Path('../../round1676/late/results').glob(f'*/1.25_0.5_0.125_1_1_{seed}.out')
 src=f'name={f.name!r}\ncount={3 if seed==4401 else 1}\n'+code
 cmd='cd /dev/shm/ae1676 && echo '+base64.b64encode(src.encode()).decode()+' | base64 -d | OPENBLAS_NUM_THREADS=1 python3'
 lines=subprocess.check_output(['mier-connect','ssh',f.parent.name,'--',cmd],timeout=170).splitlines()
 assert lines[-2].decode()==json.loads(f.read_text())['sha256']
 return np.frombuffer(zlib.decompress(base64.b64decode(lines[-1])),dtype='<f8').reshape(2,-1,35945,11)
with concurrent.futures.ThreadPoolExecutor(3) as pool:
 records=np.concatenate(list(pool.map(get,[4401,4404,4405,4406,4407,4408])),axis=1)
s=Path('../../round1719/state/solver.txt').read_text()
s=s[:s.index('def sample')]+'''def fit():
 out=[]
 for site,block in zip(['core','sensor'],records):
  data=[(r[:,:2],r[:,2:10].reshape(-1,2,4),r[:,10],True) for r in block]
'''+s[s.index('  for n in'):s.index(' return hashlib')]
exec(s.replace('for n in (2,4)','for n in (4,)')+' return out')
result=fit()
Path('fit.json').write_text(json.dumps(result))
print(result)
