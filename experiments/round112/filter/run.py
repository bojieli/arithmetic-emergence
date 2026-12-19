from concurrent.futures import ThreadPoolExecutor
import subprocess,tempfile,json
from pathlib import Path
def job(case):
 data=[[float(x) for x in line.split()] for line in subprocess.check_output([exe,*map(str,case), '400'],text=True).splitlines()]
 return dict(case=case,data=data)
with tempfile.TemporaryDirectory() as tmp:
 exe=tmp+'/test'
 subprocess.run(['c++','-O3','-std=c++17','probe.cpp','-o',exe],check=True)
 checks=subprocess.check_output([exe],text=True)
 print(checks)
 cases=[(n,k,g,e)for e in [70,35] for n in [400,800] for k,g in [(0,0),(0,.001),(0,-.001),(1,.001),(2,.001),(2,-.001),(3,.001)]]
 with ThreadPoolExecutor(4) as pool:
  results=[]
  for r in pool.map(job,cases):
   results.append(r)
   d=r['data'];print(*r['case'],len(d)-1,round(max(x[1] for x in d),4),d[0][3],flush=True)
 Path('results.json').write_text(json.dumps(dict(checks=checks,records=results)))
