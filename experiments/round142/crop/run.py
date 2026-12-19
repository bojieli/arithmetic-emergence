from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import json,subprocess as sp,tempfile,gzip
root=Path('../../round141/modal')
jobs=[json.load(gzip.open(root/f'iso{i:02d}.gz'))[0]for i in range(13)]
masks=[(4,24,2),(8,24,2),(12,24,2),(4,0,0),(4,16,5),(62,0,0)]
def work(k):
 a,b,g,L,amp,p=jobs[k]
 def evolve(mask):
  return sp.check_output([exe,*map(str,mask),tmp+f'/snap{k}'],text=True,input=f'8 1 {a} {b} 1 {g} {L} .15 {amp} {p} 1\n')
 if __import__("os").getenv("RESUME") and k not in (3,6) and Path(f"m4_{k:02d}.gz").is_file():return
 evolve((-1,0,0))
 for i,mask in enumerate(masks):
  if __import__("os").getenv("RESUME") and Path(f"m{i}_{k:02d}.gz").is_file():continue
  if i==5 and k not in (3,6):continue
  r=[list(map(float,x.split()))for x in evolve(mask).splitlines()]
  assert len(r)==161 and all(len(x)==40 for x in r)
  if i==5:
   prior=json.load(gzip.open(root/f'iso{k:02d}.gz'))[1][341:]
   err=[max(abs(x[j]-y[j])for x,y in zip(r[1:],prior))for j in range(40)]
   print('full',k,err,flush=True)
   assert max(err[2:])==0
  Path(f'm{i}_{k:02d}.gz').write_bytes(gzip.compress(json.dumps(r,separators=(',',':')).encode(),mtime=0))
  print(i,k,r[0][:7],flush=True)
if __name__=='__main__':
 with tempfile.TemporaryDirectory()as tmp:
  exe=tmp+'/crop'
  sp.run(['c++','-O3','-std=c++17','-ffp-contract=off','crop.cpp','-o',exe],check=True)
  with ThreadPoolExecutor(5)as pool:list(pool.map(work,[10,11,12,6,3,9,8,7,0,5,4,1,2]))
