from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import json,subprocess as sp,tempfile,gzip
jobs=[(a,b,.001,120,1.5,0)for a in (2,-1)for b in range(-1,5)]+[(2,2,0,120,1.5,0),(2,2,.001,120,.75,0)]+[(2,2,.001,120,1.5,p)for p in [1,-1]]+[(a,b,.001,180,1.5,0)for a,b in [(2,2),(-1,-1)]]
def job(key):
 a,b,g,L,amp,p=key
 r=[list(map(float,x.split())) for x in sp.check_output([exe],text=True,input=f'8 1 {a} {b} 1 {g} {L} .15 {amp} {p} 1\n').splitlines()]
 assert len(r)==501 and all(len(x)==40 for x in r)
 print(key,r[289][:15],flush=True)
 return [key,r]
if __name__=='__main__':
 with tempfile.TemporaryDirectory() as tmp:
  exe=tmp+'/modal'
  sp.run(['c++','-O3','-std=c++17','-ffp-contract=off','modes.cpp','-o',exe],check=True)
  with ThreadPoolExecutor(4)as pool:
   for k,r in enumerate(pool.map(job,jobs)):
    Path(f'data{k:02d}.gz').write_bytes(gzip.compress(json.dumps(r,separators=(',',':')).encode(),mtime=0))
