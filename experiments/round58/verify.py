from pathlib import Path
import tempfile,sys,shutil,subprocess
root=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as t:
 tmp=Path(t)
 for name in ['envelope','finite','replica','ticks','dispersion']:
  d=tmp/'round58'/name
  shutil.copytree(root/name,d,ignore=shutil.ignore_patterns('__pycache__'))
 shutil.copytree(root.parent/"round56/window",tmp/"round56/window")
 for name in ['slab','radius5']:
  shutil.copytree(root.parent/'round57'/name,tmp/'round57'/name)
 for name in ['envelope','finite','replica','ticks','dispersion']:
  d=tmp/'round58'/name
  for src,out in [('run','results')]+([('tables','totals'),('margins','margins'),('ambiguity','ambiguity'),('filtering','filter')] if name=='ticks' else [('aggregate','diagnostics_results'),('velocity','velocity_results')] if name=='dispersion' else []):
   f=d/(out+'.json')
   f.unlink(missing_ok=True)
   subprocess.run([sys.executable,src+'.py'],cwd=d,check=True,stdout=subprocess.DEVNULL)
   assert f.read_bytes()==(root/name/f.name).read_bytes(),(name,out)
   print(name,out,'identical',flush=True)
