from static import *
from concurrent.futures import ThreadPoolExecutor
import subprocess
def job(pair):
    tag,eps,dt=pair
    with open(f'{tag}_{eps}.bin','rb') as f,open(f'{tag}_{eps}_{dt}.raw','wb') as g:
        subprocess.run(['./evolve',str(dt),'400000',str(sorted(h1)[int(tag=='s')])],stdin=f,stdout=g,check=True)
    print(pair,flush=True)
if __name__=='__main__':
    with ThreadPoolExecutor(3) as p:list(p.map(job,[(tag,eps,dt) for dt in [.1,.05] for tag in ['b','s'] for eps in [.002,-.002]]))
