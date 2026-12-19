from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
cases={'rest':(1,0),'full':(1,1),'reverse':(1,-1),'half':(1,.5),'square':(2,1)}
jobs=[(k,w,l,h,4) for l in cases for k in (1,2) for w in (12,24) for h in ([.25,.125,.0625] if l in ['rest','full','square'] else [.25])]
jobs+=[(k,w,l,.25,8) for k in (1,2) for w in (12,24) for l in ['rest','full']]
def filename(k,w,l,h,j):return f'data/k{k}_{w}_{l}_{h}_{j}.dat'
def run(job):
 k,w,l,h,j=job;type,a=cases[l]
 name=filename(*job)
 with open(name,'wb') as f:subprocess.run(['./drive',*map(str,(k,w,type,h,j,a,128,96))],stdout=f,check=True)
 print(name,flush=True)
if __name__=='__main__':
 Path('data').mkdir(exist_ok=True)
 with ThreadPoolExecutor(2) as pool:list(pool.map(run,jobs))
