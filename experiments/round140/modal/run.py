import subprocess as sp, tempfile,json
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
jobs=[(2,2,1,.001,.15,0,1),(2,-1,1,.001,.15,0,1),(-1,2,1,.001,.15,0,1),(-1,-1,1,.001,.15,0,1),(-1,-1,0,.001,.15,0,1),(2,2,1,0,.15,0,1),(2,2,1,.001,0,0,1),(2,2,1,.001,.15,1,1),(2,2,1,.001,.15,0,0),(-1,-1,0,.001,.15,0,0)]
def job(key):
 a,b,v,g,c,p,f=key
 lines=sp.check_output([exe],input=f'8 1 {a} {b} {v} {g} 120 {c} .25 {p} {f}\n',text=True).splitlines()
 r=[list(map(float,x.split()))for x in lines]
 assert len(r)==341
 assert all(len(x)==(64+1443 if 270<=i<=295 else 64)for i,x in enumerate(r))
 print(key,r[289][:10],flush=True)
 return [key,r]
if __name__=='__main__':
 with tempfile.TemporaryDirectory()as tmp:
  exe=tmp+'/modal'
  sp.run(['c++','-O3','-std=c++17','-ffp-contract=off','modes.cpp','-o',exe],check=True)
  with ThreadPoolExecutor(4)as pool:
   with open('data.jsonl','w')as out:
    for row in pool.map(job,jobs):out.write(json.dumps(row,separators=(',',':'))+'\n');out.flush()
 import gzip
 p=Path('data.jsonl')
 Path('data.jsonl.gz').write_bytes(gzip.compress(p.read_bytes(),compresslevel=6,mtime=0))
 p.unlink()
