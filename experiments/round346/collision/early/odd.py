from math import *
import json
from pathlib import Path
r=1+.04*(.2*log(84.79318771573914)-.8)
c2=((1+1/r)/2)**2*(1+r*r)/2*(1+.20890894205034952)
data=json.loads(Path('results.json').read_text())
pairs=json.loads(Path('pairs.json').read_text())
out={}
for n,q in pairs.items():
    if 'g300a'not in n or 'tile'not in q:continue
    grid,tag=n.split('g300a')
    a=int(tag[:-2])/100
    v1=data[n]['tile']['trace']['v']
    v2=data[n[:-2]+'n1']['tile']['trace']['v']
    K=lambda vel:sum(.1*(v*v/c2)/(1+sqrt(1-v*v/c2)) for v in vel)
    u=[(x-y)/(2*a)for x,y in zip(v1,v2)]
    item=out.setdefault(grid,{})[a]=dict(eligible=q['tile']['eligible'],Dodd=(K(v1)-K(v2))/2,
        Dodd_per_A=(K(v1)-K(v2))/(2*a),Deven_per_A2=(K(v1)+K(v2))/(2*a*a),
        quadratic=sum(.1*x*x/(2*c2)for x in u),diagnostics={})
    for channel in ('tile','point'):
        for readout in ('primary','projection'):
            estimate=q[channel][readout]
            item['diagnostics'][channel+'_'+readout]=dict(Todd=estimate['odd'],Todd_per_A=estimate['odd']/a,Teven_per_A2=estimate['final']/a**2)
for g,rec in out.items():
    if .05 not in rec or .10 not in rec:continue
    z=rec['ratios']={}
    for k in ['Dodd',*rec[.05]['diagnostics']]:
        def value(a):return rec[a]['Dodd']if k=='Dodd'else rec[a]['diagnostics'][k]['Todd']
        z[k]=abs(value(.05)/value(.1))if value(.10)else None
    print(g,z)
Path('odd.json').write_text(json.dumps(out,indent=1,allow_nan=False)+'\n')
