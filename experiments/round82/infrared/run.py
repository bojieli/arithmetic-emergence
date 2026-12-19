from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import tempfile,subprocess,json
ref=json.loads(Path('spectrum.json').read_text())
cases=[(r,a) for r in ref if r['N']==6000 or (r['N'] in [600,3000] and abs(r['ppm'])==1000) for a in (1e-7,1e-8)]
with tempfile.TemporaryDirectory() as d:
 exe=d+'/test'
 subprocess.run(['c++','-O3','-std=c++17','direct.cpp','-o',exe],check=True)
 def score(case):
  r,a=case
  text=subprocess.check_output([exe,str(r['N']),str(r['ppm']),str(a)],text=True)
  z=[list(map(float,line.split())) for line in text.splitlines()]
  err=z[2][1]/r['peak'][2]-1
  print(r['N'],r['ppm'],a,'%.5g'%z[2][1],'%.5g'%err,'%.5g'%z[-1][1],flush=True)
  return dict(ref=r,seed=a,measurements=z,err=err)
 with ThreadPoolExecutor(4) as p:out=list(p.map(score,cases))
Path('results.json').write_text(json.dumps(out,indent=1))
