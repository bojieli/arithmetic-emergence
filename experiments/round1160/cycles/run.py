from concurrent.futures import ThreadPoolExecutor
import subprocess,itertools
def go(job):
 return subprocess.check_output(['./cycle',*map(str,job)],text=True).strip()
jobs=[(n,w,b,d,dt) for n,w,b in itertools.product([5,7,9,11],[0,.35],[0,1]) for dt in [.05,.025] for d in ([1,2,4,8,16,32] if dt==.05 else [16,32])]
with ThreadPoolExecutor(4) as p:
 for s in p.map(go,jobs):print(s,flush=True)
