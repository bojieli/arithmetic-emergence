from concurrent.futures import ThreadPoolExecutor
from itertools import combinations
import subprocess as sp,sys
def run(job):
 n,a,b=job
 with open(f'fixed{n}_{a}_{b}.log','w') as o:
    sp.run([sys.executable,'fixed.py',str(a),str(b),str(n)],stdout=o,check=True)
with ThreadPoolExecutor(12) as pool:
 jobs=[(n,a,b) for n in [60,72,84,120] for a,b in combinations([i for i in range(4,31) if n%i==0],2)]
 print(len(jobs),flush=True)
 list(pool.map(run,jobs))
 print('DONE')
