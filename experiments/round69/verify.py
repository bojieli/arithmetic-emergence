from pathlib import Path
import subprocess,tempfile,shutil,sys
root=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as tmp:
 t=Path(tmp)
 for sub in ('round66/mesh','round66/joint','round67/transfer','round68/matched','round68/isolate'):
  shutil.copytree(root.parent/sub,t/sub)
 for key in ['asymmetric','transport','observer','extension','collective']:
  q=t/'round69'/key
  shutil.copytree(root/key,q,ignore=shutil.ignore_patterns('results.json','transport.svg'))
  for script,out in [('run','results.json')]+([('figure','transport.svg')] if key=='transport' else []):
   subprocess.run([sys.executable,script+'.py'],cwd=q,check=True,stdout=subprocess.DEVNULL)
   assert (q/out).read_bytes()==(root/key/out).read_bytes(),key
   print(key,out,'identical')
