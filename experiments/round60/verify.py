from pathlib import Path
import tempfile,subprocess,sys,shutil
root=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as tmp:
 tmp=Path(tmp)
 shutil.copytree(root.parent/'round59/volume',tmp/'round59/volume')
 for d in ('erase','instant'):
  path=tmp/'round60'/d
  shutil.copytree(root/d,path,ignore=shutil.ignore_patterns('*.json'))
  for task,name in [('run','results')]+([('cancellation','cancellation')] if d=='erase' else []):
   subprocess.run([sys.executable,task+'.py'],cwd=path,check=True,stdout=subprocess.DEVNULL)
   out=name+'.json'
   assert (root/d/out).read_bytes()==(path/out).read_bytes()
   print(d,out,'identical',flush=True)
 shutil.copytree(root.parent/'round59/directions',tmp/'round59/directions')
 path=tmp/'round60/orientation'
 shutil.copytree(root/'orientation',path,ignore=shutil.ignore_patterns('*.json','__pycache__'))
 for task,name in [('run','results'),('bound','bound'),('certificate','certificate'),('distance','distance'),('aperture','aperture'),('summarize','summary')]:
  subprocess.run([sys.executable,task+'.py'],cwd=path,check=True,stdout=subprocess.DEVNULL)
  out=name+'.json'
  assert (root/'orientation'/out).read_bytes()==(path/out).read_bytes()
  print('orientation',out,'identical')
 for folder,checks in [('slowgate',[('run','results'),('defect','defect'),('echo','echo'),('switch','switch')]),('harmonic',[('run','results'),('details','details_results'),('replay_phase','phase_results'),('margin','margin_results')])]:
  path=tmp/'round60'/folder
  shutil.copytree(root/folder,path)
  for task,name in checks:
   out=name+'.json'
   (path/out).unlink()
   subprocess.run([sys.executable,task+'.py'],cwd=path,check=True,stdout=subprocess.DEVNULL)
   assert (root/folder/out).read_bytes()==(path/out).read_bytes()
   print(folder,out,'identical')
  if folder=='harmonic':subprocess.run([sys.executable,'verify.py'],cwd=path,check=True,stdout=subprocess.DEVNULL)
