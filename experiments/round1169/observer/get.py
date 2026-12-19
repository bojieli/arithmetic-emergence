import subprocess,sys,numpy as np
from pathlib import Path
from catalog import jobs
base=Path('../../round1166/shared')
def collect(name):
 src,host,h,k,v=jobs[name]
 r,tag=name.split('-')
 path='/dev/shm/r'+r+'/'+tag+'.bin'
 for dest,script,args,keys in [(base,'grid.py',[v,h],['p','q']),(Path('.'),'extract.py',[h],['e'])]:
  target=dest/(name+'.npz')
  if target.exists():continue
  part=target.with_suffix('.tmp')
  if r=='1150' and dest==base:
   alt=Path('../../round1167/offset')/target.name
   if alt.exists() and (alt.parent/'1150.sha256').exists():
    import os
    os.link(alt,target);continue
  cmd='test -s '+path+' && OPENBLAS_NUM_THREADS=1 python3 - '+path+' '+str(k)+' '+' '.join(map(str,args))
  with (dest/script).open('rb') as inp,part.open('wb') as out:
   p=subprocess.run(['mier-connect','ssh',host,'--',cmd],stdin=inp,stdout=out)
  if p.returncode!=0:print(name,'unavailable',p.returncode);return
  with np.load(part) as f:
   for key in keys:assert len(f[key])==8001 and np.isfinite(f[key]).all()
  part.rename(target)
  print('ready',target,flush=True)
for name in sys.argv[1:]:collect(name)
