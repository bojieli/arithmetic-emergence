from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess,json,tempfile
jobs=[(8,1,a,b,sign,1,g,120,.15,1) for a,b,sign,g in [(-1,-1,0,.001),*[(2,b,1,.001)for b in [2,0,1,3,4,-1]],(-1,2,1,.001),(-1,-1,1,.001),*[(2,b,1,0.)for b in range(5)]]]
import sys
tag=sys.argv[1] if len(sys.argv)>1 else ''
if tag=='holdout':
    done=set(jobs)
    jobs=[(8,1,a,b,1,1,.001,120,.15,1) for a in range(-1,5) for b in range(-1,5) if (8,1,a,b,1,1,.001,120,.15,1) not in done]
    assert len(jobs)==28
def trial(j):
    raw=subprocess.check_output([exe,*map(str,j)],text=True)
    rows=[list(map(float,x.split())) for x in raw.splitlines()]
    assert len(rows)==341 and all(len(x)==31 for x in rows)
    print(j,rows[-1][27:],flush=True)
    return j,rows
with tempfile.TemporaryDirectory()as tmp:
    exe=Path(tmp)/'wave'
    source=Path('wave.cpp').read_text()
    if tag:source=source.replace('A=1.5*','A=3.0*').replace('D=1.5*','D=3.0*')
    subprocess.run(['c++','-std=c++17','-O3','-I.','-x','c++','-','-o',exe],input=source,text=True,check=True)
    with ThreadPoolExecutor(3)as pool:
        records=[]
        for z in pool.map(trial,jobs):
            records.append(z);Path(tag+'results.json').write_text(json.dumps(records))
