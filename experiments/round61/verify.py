from pathlib import Path
import shutil,tempfile,subprocess,sys
root=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as t:
 d=Path(t)
 shutil.copytree(root.parent/"round60/orientation",d/"round60/orientation")
 q=d/'round60/instant'
 q.mkdir(parents=True)
 shutil.copy(root.parent/'round60/instant/samples.txt',q)
 for folder in ['precision','reference','long','twopass']:
  p=d/'round61'/folder
  shutil.copytree(root/folder,p,ignore=shutil.ignore_patterns('*.json','*.svg','__pycache__'))
  for src,out in [('run.py','results.json')]+{'twopass':[('mixing.py','mixing.json')],'long':[('figure.py','retention-time.svg')],'reference':[('validation.py','validation.json')]}.get(folder,[]):
   subprocess.run([sys.executable,src],cwd=p,check=True,stdout=subprocess.DEVNULL)
   assert (p/out).read_bytes()==(root/folder/out).read_bytes(),folder
   print(folder,out,'identical')
