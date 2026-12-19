"""Python 3, C++17. Compute exact integer certificate and finite quotient sweeps."""
from collections import defaultdict
from pathlib import Path
import json,tempfile,subprocess,os
root=Path(__file__).resolve().parent
a={(0,0,0):1}
for r in range(1,11):
    b=defaultdict(int)
    for (x,y,z),v in a.items():
        for p in ((x+1,y,z),(x-1,y,z),(x,y+1,z+x),(x,y-1,z-x)):
            b[p]-=v
    b[0,0,0]=8**r
    a=b
square=sum(v*v for p,v in a.items() if p!=(0,0,0))
assert square*10000**2 < (2705*8**10)**2
assert 2705/10000+1/2048<.271
certificate=dict(order=10,squared_norm_numerator=square,denominator=8**20)
with tempfile.TemporaryDirectory() as tmp:
    exe=Path(tmp)/'wave'
    subprocess.run([os.getenv('CXX','c++'),'-std=c++17','-O3',str(root/'wave.cpp'),'-o',str(exe)],check=True)
    raw=subprocess.check_output([exe],text=True).splitlines()
rows=[]
early={}
for l in raw:
    n,A,V,start,stop,core,c,m,rms,center=map(float,l.split())
    row=dict(n=int(n),amplitude=A,V=V,start=int(start),stop=int(stop),mean_core=core,min_abs_center=c,max_exterior=m,center_template_rms=rms,last_center=center)
    rows.append(row)
    if stop==4:
        assert abs(early.setdefault((A,V),center)-center)<1e-12
    if V and 1.07<=A<=1.2:
        assert c>.42 and m<.32 and core>.52
    if stop==2048:print(int(n),A,round(V,2),*(round(x,6) for x in (core,c,m,rms)))
assert len(rows)==108
(root/'results.json').write_text(json.dumps(dict(certificate=certificate,windows=rows),indent=2)+'\n')
