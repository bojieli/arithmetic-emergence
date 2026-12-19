set -eu
cd "$(dirname "$0")"
d=$(cat host)
sed 's/n=2\*math.lcm(a,b0)/n=int(sys.argv[3])/' mix.py >fixed.py
cat >pool.py <<'PY'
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
PY
COPYFILE_DISABLE=1 tar cf - pool.py fixed.py |ssh cloudml "cd $d && tar xf - 2>/dev/null && { OPENBLAS_NUM_THREADS=1 nohup python3 pool.py >pool.log 2>&1 </dev/null & echo \$! >pool.pid; }"
