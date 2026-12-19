from pathlib import Path
import json,tempfile,subprocess,concurrent.futures
with tempfile.TemporaryDirectory() as t:
    exe=t+'/test'
    subprocess.run(['c++','-O3','-std=c++17','model.cpp','-o',exe],check=True)
    with concurrent.futures.ThreadPoolExecutor(3) as pool:
        txt=''.join(pool.map(lambda mode:subprocess.check_output([exe,str(mode)],text=True),range(12)))
r=[dict(zip('R mode energy max_drift clock ray peak_curvature W Y alt'.split(),map(float,s.split()))) for s in txt.splitlines()]
assert len(r)==48 and all(abs(x['energy']-.5)<1e-12 for x in r)
for a,b in [(0,1),(0,2),(0,3),(4,5),(6,7),(8,9),(10,11)]:
    print(a,b)
    for i in range(4):
        print([round(r[4*a+i][k]-r[4*b+i][k],9) for k in ('clock','ray','W','Y','peak_curvature')])
Path('results.json').write_text(json.dumps(r,indent=2)+'\n')
for i in range(0,12,2):
    if i==2:continue
    diffs=[abs(r[i*4+j]['ray']-r[(i+1)*4+j]['ray']) for j in range(4)]
    if i==0:assert all(3.8<a/b<4.2 for a,b in zip(diffs,diffs[1:]))
    if i==4:assert diffs[-1]>.2
assert abs(r[3]['ray']-r[11]['ray'])>.8
assert all(x['max_drift']<5e-6 for x in r if x['R']==80)
