from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
def work(job):
 f,m,q,s,h,dt,T,e=job
 name=f'extra_{f}_{m}_{q}_{s}_{h}_{dt}_{T}_{e}.txt'
 if Path(name).exists():return
 with open(name,'w') as out:subprocess.check_call(['./extra',f+'_'+m+'.bin',*map(str,job[2:]),'1'],stdout=out)
 print(name,flush=True)
if __name__=='__main__':
 jobs=[(f,'uniform',0,-2,1,.1,30000,0) for f in ['mixed','weak']]
 jobs+=[('mixed','solo',0,1,h,dt,2000,0) for h,dt in [(1,.05),(.5,.05),(1,.025)]]
 jobs+=[(f,'uniform',0,0,1,.1,30000,e) for e in [.005,-.005,.02,-.02] for f in ['mixed','weak']]
 jobs+=[('mixed','uniform',0,0,1,.05,30000,0),('mixed','uniform',0,-2,1,.05,30000,0)]
 with ThreadPoolExecutor(6) as pool:list(pool.map(work,jobs))
