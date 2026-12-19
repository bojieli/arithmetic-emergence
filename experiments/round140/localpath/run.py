from pathlib import Path
import sys
import subprocess,tempfile,json
from concurrent.futures import ThreadPoolExecutor
jobs=[(8,1,a,b,s,1,g,120,.15,1) for a,b,s,g in [(-1,-1,0,.001),(2,2,1,.001),(2,0,1,.001),(2,1,1,.001),(2,3,1,.001),(2,4,1,.001),(2,-1,1,.001),(-1,2,1,.001),(-1,-1,1,.001),(2,2,1,0)]]
extended='more' in sys.argv
if extended:
    initial=set(jobs)
    jobs=[(8,1,a,b,1,1,g,120,.15,1) for g in [.001,0] for a in range(-1,5) for b in range(-1,5)
          if (g or min(a,b)>=0) and (8,1,a,b,1,1,g,120,.15,1) not in initial]
    assert len(jobs)==52
def trial(j):
    raw=subprocess.check_output([exe,*map(str,j)],text=True)
    r=[list(map(float,t.split()))for t in raw.splitlines()]
    assert len(r)==341 and all(len(t)==25 for t in r)
    print(j,r[-1][21:],flush=True)
    return j,r
with tempfile.TemporaryDirectory()as tmp:
    exe=Path(tmp)/'wave'
    subprocess.run(['c++','-O3','-std=c++17','wave.cpp','-o',exe],check=True)
    with ThreadPoolExecutor(3) as pool:
        rows=[]
        for z in pool.map(trial,jobs):
            rows.append(z)
            Path('extended.json' if extended else 'results.json').write_text(json.dumps(rows))
