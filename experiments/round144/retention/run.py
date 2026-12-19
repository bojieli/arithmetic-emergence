from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import json,subprocess as sp,tempfile,gzip
root=Path('../../round141/modal')
jobs=[json.load(gzip.open(root/f'iso{i:02d}.gz'))[0]for i in range(13)]
def work(k):
 a,b,g,_,amp,p=jobs[k]
 def evolve(L,mask,free=False):
  return sp.check_output([exe,*map(str,mask),tmp+f'/snap{k}']+(['free']if free else []),text=True,input=f'8 1 {a} {b} 1 {g} {L} .15 {amp} {p} 1\n')
 evolve(120,(-1,0,0))
 for L in ([120,240]if k in (3,6)else [240]):
  for free in (True,False):
   r=[list(map(float,x.split()))for x in evolve(L,(4,16,5),free).splitlines()]
   assert len(r)==861
   if not free and L==120:
    prior=json.load(gzip.open(f'../../round142/crop/m4_{k:02d}.gz'))
    assert [x[:40]for x in r[:161]]==prior
   Path(f'd{k}_{L}_{int(free)}.gz').write_bytes(gzip.compress(json.dumps(r,separators=(',',':')).encode(),mtime=0))
   print(k,L,free,r[-1][:8],flush=True)
if __name__=='__main__':
 with tempfile.TemporaryDirectory()as tmp:
  exe=tmp+'/evolution'
  sp.run(['c++','-O3','-std=c++17','-ffp-contract=off','evolve.cpp','-o',exe],check=True)
  with ThreadPoolExecutor(4)as pool:list(pool.map(work,[3,6,0,9]))
