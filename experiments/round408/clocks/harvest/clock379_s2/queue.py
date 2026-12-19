from pathlib import Path
import os, time, subprocess as sp,sys
print("energy center",sp.run([sys.executable,"energy.py",sys.argv[1]]).returncode,flush=True)
src=Path('launch.py').read_text()
for N,T,R in [(540,246,20),(700,246,20),(700,420,20),(700,640,20),(700,420,24),(700,640,24)]:
 for dt in [.25,.125]:
  if int(os.environ['END'])-time.time()<600:sys.exit()
  d=Path(f'n{N}t{T}r{R}dt{dt}')
  d.mkdir()
  for name in ('vary',f'profile{R}.bin'):(d/name).symlink_to(Path(name).resolve())
  s=src.replace('540',str(N)).replace('420',str(T)).replace('210:',f'{T//2}:').replace(',20,dt',f',{R},dt').replace('R=20',f'R={R}').replace('(.25,.125)',f'({dt},)').replace('(1.2,1.,1.1,.9)','(1.2,1.)')
  (d/'run.py').write_text(s)
  with (d/'log').open('w') as f:
   result=sp.run([sys.executable,'run.py',sys.argv[1]],cwd=d,stdout=f,stderr=sp.STDOUT)
  print(d,result.returncode,flush=True)
  if result.returncode:break
