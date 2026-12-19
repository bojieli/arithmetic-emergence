from catalog import *
from pathlib import Path
import sys,subprocess,os
base=Path('../../round1166/shared')
for n in sys.argv[1:]:
 v,h,rest,mov=cases[n]
 for tag in rest+mov:
  if tag not in jobs:continue
  r,f=tag.split('-')
  if not Path('../../round'+jobs[tag][0]+'/compact/'+f+'-modes.npz').is_file():continue
  subprocess.run([sys.executable,'get.py',tag],check=True)
 def available(tag):
  return (base/(tag+'.npz')).is_file() and Path(tag+'.npz').is_file()
 if not all(map(available,rest+mov)):
  print(n,'pending',*[k for k in rest+mov if not available(k)])
  continue
 for exe in ['holdout','paired'] if n not in ['newhalf','newmid'] else ['holdout']:
  out=Path(n+'-'+exe+'.log')
  if out.exists():continue
  tmp=out.with_suffix('.part')
  with tmp.open('w') as f:subprocess.run([sys.executable,exe+'.py',n],stdout=f,check=True)
  tmp.rename(out)
  print(out,flush=True)
