from pathlib import Path
import sys,os,subprocess as sp,time
src=Path('vary.cu').read_text()
assert src.count('double center=h.u[59]/h.u[30]')==1
Path('energy.cu').write_text(src.replace('double center=h.u[59]/h.u[30]','double center=h.u[62]/h.u[10]'))
sp.run(['/usr/local/cuda/bin/nvcc','-arch=native','-O3','energy.cu','-o','energy'],check=True)
s=Path('launch.py').read_text().replace('0,31,60','0,11,63').replace('1.2,1.,1.1,.9','1.2,1.')
s=s.replace('if abs(u-target)', 'if target==0 or abs(u-target)')
assert '0,11,63' in s
d=Path('energycenter');d.mkdir()
for name,target in [('vary','energy'),('profile20.bin','profile20.bin')]:
 (d/name).symlink_to(Path(target).resolve())
(d/'run.py').write_text(s)
with (d/'log').open('w') as f:
 sp.run([sys.executable,'run.py',sys.argv[1]],cwd=d,stdout=f,stderr=sp.STDOUT,check=True)
