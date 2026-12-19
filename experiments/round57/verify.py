"""Reanalyze stored wave measurements in a temporary copy without GPU access."""
import tempfile,shutil,sys,subprocess
from pathlib import Path
base=Path(__file__).resolve().parent
jobs={'round56':'scaling similarity amplitude/matched amplitude leftgate write window','round57':'fourier phase slab capture work contiguous radius5 spectral jointclock causal'}
extras={'causal':[('faster','fast')],'jointclock':[('cycles','cycles'),('analyze_dense','dense/results'),('checks','checks'),('dispersion','dispersion'),('contraction','contraction')],'leftgate':[('audit','audit'),('followup','midpoint')],'write':[('compare','matched')],'window':[('compare','matched')],'amplitude':[('contrast','contrasts')],'contiguous':[('summary','summary')],'radius5':[('summary','summary')]}
with tempfile.TemporaryDirectory() as tmp:
 t=Path(tmp)
 for n in (['round56'] if base.name=='round56' else ['round56','round57']):
  shutil.copytree(base.parent/n,t/n,ignore=shutil.ignore_patterns('__pycache__','tmp*','*.part'))
 for key in sys.argv[1:] or jobs[base.name].split():
  root=t/base.name/key
  for src,out in [('analyze' if key in ('contiguous','radius5') else 'run','results')]+extras.get(key,[]):
   result=root/(out+'.json');result.unlink(missing_ok=True)
   subprocess.run([sys.executable,src+'.py'],cwd=root,stdout=subprocess.DEVNULL,check=True)
   assert (base/key/(out+'.json')).read_bytes()==result.read_bytes(),(key,out)
   if src=='contrast':assert (root/'matched/contrasts.json').read_bytes()==(base/key/'matched/contrasts.json').read_bytes()
   print(key,out,'identical',flush=True)
