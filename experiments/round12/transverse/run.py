import json,subprocess as sp,tempfile
from pathlib import Path
rows=[]
with tempfile.TemporaryDirectory() as d:
 exe=d+'/test'
 sp.run(['c++','-O3','-std=c++17','test.cpp','-o',exe],check=True)
 for N,m,p,a in [(32,24,j,.03) for j in (2,3,4,6,12)]+[(32,48,12,.03),(32,24,12,.003),(40,24,12,.03)]:
    raw=sp.check_output([exe,*map(str,[N,m,1,8,5,0,48,0,p,a])],text=True)
    result=[dict(zip('N sub period kick time gain drift variance'.split(),map(float,line.split()))) for line in raw.splitlines()]
    print(result[-1],flush=True);rows.append(result)
Path('results.json').write_text(json.dumps(rows,indent=2)+'\n')
