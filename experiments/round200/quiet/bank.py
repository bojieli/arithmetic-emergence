from pathlib import Path
from array import array
import subprocess,tempfile,json,gzip
with tempfile.TemporaryDirectory()as d:
 exe=d+'/pred'
 subprocess.run(['c++','-std=c++17','-O3','predict.cpp','-o',exe],check=True)
 jobs=[(2,36,m,b,k/100,k/100)for k in range(-16,17)for m in [1,2]for b in range(3)]
 vals=subprocess.check_output([exe],input=''.join(' '.join(map(str,j))+'\n' for j in jobs),text=True).splitlines()
 x=array('d')
 for j,line in zip(jobs,vals,strict=True):
  v=list(map(float,line.split()));assert len(v)==1300
  for k in range(0 if j[3]==0 else 2,4):x.extend(v[k::4])
 assert len(x)==33*16*325
 Path('bank.bin').write_bytes(x.tobytes())
x=array('d')
for r in gzip.open('inputs.gz'):x.extend(json.loads(r)[:265])
assert len(x)==1150*265
Path('obs.bin').write_bytes(x.tobytes())
