import json
from pathlib import Path
v=json.load(open('../diagnostic/plan.json'))
z=[]
for d in v:
    if d['group']=='control' or (d['group'] in ('free','empty','heavy','light','disp') and d['k'] in (0,.15) and d['R']==20):
        d['args'][4]=d['dt'];d['precision']='single'
        z.append(d)
for name,dt,prec in [('half',.125,'single'),('double',.25,'double')]:
    for d in v:
        if d['group']=='control' and d['R']==20 and d['k'] in (0,.15):
            x=dict(d,group=name,name=d['name'].replace('control',name),dt=dt,precision=prec,args=d['args'].copy())
            x['args'][2]=x['args'][4]=dt;z.append(x)
json.dump(z,open('plan.json','w'),indent=1)
with open('jobs.txt','w') as file:
 for d in z:print(d['name'],d['precision'],*d['args'],file=file)
