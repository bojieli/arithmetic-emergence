import score as s,numpy as np
from pathlib import Path
for f in Path('../../round1524/shared/results/1466').glob('*/*.out'):
 _,h,d,_,_,seed=map(float,f.stem.split('_'))
 if (h,d)!=(1,.125):continue
 x=np.array(s.json.loads((Path('../../round1525/launch/results/1466')/f.parent.name/f.name).read_text()))
 y=np.fromfile(f,dtype='<f8')
 linear=x[0]*np.sin(np.arange(len(y))*.01)+x[1]
 for v in [.006,.003,.0015]:
  t=v/.006
  s.signals[h,d,int(seed),v]=x,t*linear+t**3*(y-linear)
import tempfile,os
with tempfile.TemporaryDirectory() as tmp:
 cwd=os.getcwd();os.chdir(tmp)
 s.scaling()
 with open('scaling.csv') as f:rows=list(s.csv.DictReader(f))
 assert len(rows)==8
 for r in rows:
  assert max(abs(float(r[k])-8) for k in ['first','second','ratio'])<1e-7
  assert float(r['cubic'])<1e-12
 os.chdir(cwd)
print('Synthetic cubic fixture only, all 8 directions passed.')
