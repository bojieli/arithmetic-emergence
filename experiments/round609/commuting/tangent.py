from concurrent.futures import ThreadPoolExecutor
import subprocess
from pathlib import Path
def work(job):
 f,m,q,s,h,dt,T=job
 name=f'tan_{f}_{m}_{q}_{s}_{h}_{dt}_{T}.txt'
 if Path(name).exists():return
 with open(name,'w') as out:subprocess.check_call(['./tangent',f+'_'+m+'.bin',*map(str,job[2:])],stdout=out)
 print(name,flush=True)
if __name__=='__main__':
 jobs=[(f,m,q,s,1,.1,30000) for f in ['mixed','weak'] for m in ['uniform','solo'] for q,s in ([(0,0)] if m=='uniform' else [])+[(0,1),(1,1),(2,1)]]
 with ThreadPoolExecutor(6) as pool:list(pool.map(work,jobs))
