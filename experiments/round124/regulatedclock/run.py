"""Response to the R122 screened Green function. Python 3 + C++17."""
import os,subprocess,json,tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
P=Path(__file__).parent
cfg=[(m,r,N,5,1,b) for m,N in ((8,6400),(8,12800),(16,12800)) for r in (1,5) for b in (1.,1.94576685434)]
cfg+=[(8,r,6400,cut,law,1.) for r in (1,5) for cut,law in [(6,1),(5,0),(5,2)]]
def run(c):
    text=subprocess.check_output([exe],text=True,input=' '.join(map(str,c))+'\n')
    columns='t phase momentum displacement ray_phase ray_momentum ray_displacement norm_change center ray_center mean mean_phase H velocity'.split()
    rows=[dict(zip(columns,map(float,line.split()))) for line in text.splitlines()]
    assert len(rows)==4
    assert max(abs(a['norm_change']) for a in rows)<1.e-17
    f=rows[-1]
    err=[f[k]/f['ray_'+k]-1 for k in ('phase','momentum','displacement')]
    print(c,*(round(f[k]*1e9,5) for k in ('phase','momentum','displacement')),*(round(x,6) for x in err),flush=True)
    return dict(case=c,trace=rows,errors=err)
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'wave'
    subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',str(P/'solve.cpp'),'-o',exe],check=True)
    with ThreadPoolExecutor(3) as pool:results=list(pool.map(run,cfg))
for i,r in enumerate(results[:12]):
    assert max(abs(x) for x in r['errors'][:2])<.10
for r in results[12:]:
    a=results[0 if r['case'][1]==1 else 2]['trace'][-1]
    r['delta']={k:r['trace'][-1][k]/a[k]-1 for k in ('phase','momentum','displacement')}
(P/'results.json').write_text(json.dumps(results,indent=1)+'\n')
