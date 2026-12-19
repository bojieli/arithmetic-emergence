from math import pi,sin,sqrt
from pathlib import Path
import json,tempfile,subprocess
q=.8651534144943511
h=.6295882304218697
cfg=[(n,2*n,q,h,d,b,.03,0,r) for n,d,r in [(16,48,2),(16,48,4),(24,48,4),(32,64,4)] for b in (0,4)]
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'field'
    subprocess.run(['c++','-std=c++17','-O3','wave.cpp','-o',exe],check=True)
    lines=iter(subprocess.check_output([exe],input=''.join(' '.join(map(str,row))+'\n' for row in cfg),text=True).splitlines())
out=[]
for conf in cfg:
    rows=[list(map(float,next(lines).split())) for _ in range(33)]
    ed=max(abs(x[3]/rows[0][3]-1) for x in rows)
    qd=max(abs(x[4]/rows[0][4]-1) for x in rows)
    peak=max(rows,key=lambda x:x[2])
    print(conf[4:],ed,qd,'peak',peak[:3],'640',rows[32][2],'end',rows[-1][2])
    assert ed<1e-4 and qd<1e-9
    out.append(dict(config=conf,energy_drift=ed,charge_drift=qd,peak=peak,trace=rows))
Path('results.json').write_text(json.dumps(out,indent=1)+'\n')
