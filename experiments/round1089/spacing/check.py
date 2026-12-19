from pathlib import Path
import sys,os,subprocess,csv
from tempfile import TemporaryDirectory
root=Path(__file__).resolve().parent
os.chdir(root/'../../round1079/scan')
sys.path.insert(0,os.getcwd())
import score as S
sys.path.insert(0,str(root/'../../round1082/stretch'))
from snapshot import verify,digest
import numpy as np
def ssh(host,cmd):
 assert host in ['cloudml','cloudml2','cloudml3']
 return subprocess.check_output(['mier-connect','ssh',host,'--','cd /public-tools/r1089 && '+cmd],timeout=120)
def inputs():
 for line in (root/'dispatch.log').read_text().splitlines():
  if line.startswith('tar:'): continue
  if line.startswith('cloudml'):
   host=line
   if 'fetch' in sys.argv:
    remote=ssh(host,'sha256sum init.py reduce.py run.sh move.cu worker.sh lane.sh').decode().splitlines()
    assert all(digest(root/a.split()[1])==a.split()[0] for a in remote)
   continue
  g,w,h,r,law,T,pid=line.split()
  assert g.isdigit() and w in ['80','120','200'] and (h,r) in [('.02','2'),('.04','1')]
  assert (law,T) in [('high','960'),('rest','980')]
  name=f'{law}_m200_{h}_{T}_{r}'
  folder=root/('axial' if h=='.02' else 'radial')/(w if law=='high' else 'ref')
  stem=folder/name
  if 'fetch' in sys.argv and not stem.with_suffix(stem.suffix+'.txt').exists():
   status=ssh(host,f'if test -s {g}/{name}.txt;then echo done;elif test -f {g}/{name}.tmp;then wc -l <{g}/{name}.tmp;elif kill -0 {pid} 2>/dev/null;then echo queued;else echo check-worker;fi').decode().strip()
   print(host,g,name,status)
   if status=='done':
    folder.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=folder) as tmp:
     files=[name+'.npy',name+'.txt']
     for f in files:(Path(tmp)/f).write_bytes(ssh(host,f'cat {g}/{f}'))
     sums=ssh(host,f'cd {g} && sha256sum '+' '.join(files)).decode().splitlines()
     assert sums==[digest(Path(tmp)/f)+'  '+f for f in files]
     verify(Path(tmp)/name,int(T))
     (folder/'hashes.txt').write_text('\n'.join(sums)+'\n')
     for f in files:(Path(tmp)/f).replace(folder/f)
  if Path(str(stem)+'.txt').exists():
   for line in (folder/'hashes.txt').read_text().splitlines():
    val,f=line.split()
    assert digest(folder/f)==val
   verify(stem,int(T))
  yield (h,int(w) if law=='high' else 0),stem
jobs=dict(inputs())
assert len(jobs)==6
ref=S.refpath;run=S.moving
def calc(w,dt,a,b):
 S.refpath=lambda *args:a
 S.moving=lambda *args:b
 try:return next(S.metrics('m',w,dt))
 finally:S.refpath=ref;S.moving=run
for w in (80,120,200):
 baseline=calc(w,.02,ref('m',.02),run('m',w,.02))
 original,=[x for x in csv.DictReader(open('main.csv')) if x['q']=='m' and int(x['d'])==w and float(x['dt'])==.02]
 fields=['second','first','fixed','unitPct','lateL','lateU','witness']
 for k in fields:assert np.isclose(baseline[k],float(original[k]),rtol=1e-10,atol=1e-8)
 print('validated archived M',w,baseline['second'])
 a,b=ref('m',.01),run('m',w,.01)
 if not all(Path(str(f)+'.txt').exists() for f in [a,b]):continue
 control=calc(w,.01,a,b)
 print('fixed dt control',w,{k:float(control[k]) for k in fields})
 for h in ['.02','.04']:
  if (h,w) not in jobs:continue
  a,b=jobs[h,0],jobs[h,w]
  if not all(Path(str(f)+'.txt').exists() for f in [a,b]):continue
  fine=calc(w,.01,a,b)
  delta=fine['second']-control['second']
  plane,=[float(x.split('second ')[1].split()[0]) for x in (root/'plane.log').read_text().splitlines() if x.startswith(f'h {h} d {w} ')]
  print('h',h,w,{k:float(fine[k]) for k in fields},'second shift',delta,'plane',plane,'pass',fine['second']>30 if w!=80 else fine['second']>plane and abs(delta)<5)
