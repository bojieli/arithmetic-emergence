from concurrent.futures import ThreadPoolExecutor
import subprocess,itertools
def go(job):
 return subprocess.check_output(['./cycle',*map(str,job)],text=True).strip()
jobs=[(n,0,k,d,dt) for n in [11,13,15,17,19] for k in range(1,n//2+1) for dt in [.05,.025] for d in ([128,256,512,1024] if dt==.05 else [512,1024])]
with ThreadPoolExecutor(4) as p:
 for s in p.map(go,jobs):print(s,flush=True)
