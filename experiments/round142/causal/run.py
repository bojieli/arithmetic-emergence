from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import tempfile,subprocess,json
jobs=[(8,1,a,b,s,1,g,120,.15,1)for a,b,s,g in [(-1,-1,0,.001),*[(2,b,1,.001) for b in [2,0,1,3,4,-1]],(-1,2,1,.001),(-1,-1,1,.001),*[(2,b,1,0)for b in range(5)]]]
import sys
extension='more' in sys.argv
if extension:
    initial=set(jobs)
    jobs=[(8,1,a,b,1,1,.001,120,.15,1)for a in range(-1,5) for b in range(-1,5) if (8,1,a,b,1,1,.001,120,.15,1) not in initial]
    assert len(jobs)==28
def trial(j):
    raw=subprocess.check_output([exe,*map(str,j)],text=True)
    r=[list(map(float,x.split()))for x in raw.splitlines()]
    assert len(r)==401 and all(len(t)==66 for t in r)
    print(j,r[-1][58:],flush=True)
    return j,r
with tempfile.TemporaryDirectory()as tmp:
    exe=Path(tmp)/'wave'
    subprocess.run(['c++','-std=c++17','-O3','wave.cpp','-o',exe],check=True)
    with ThreadPoolExecutor(3) as pool:
        records=[]
        for a in pool.map(trial,jobs):
            records.append(a);Path('more.json' if extension else 'results.json').write_text(json.dumps(records))
