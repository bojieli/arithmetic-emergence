import json,sys,numpy as np
sys.path.insert(0,'../motion')
import run
D=json.load(open('results.json'))
v=D['records']
for x in v.values():
 if x['j']!=2:continue
 r=v[x['group']+'_0_0']
 a=run.inspect(x)[1];b=run.inspect(r)[1]
 t=np.array(a['t']);ix=t>=123
 vel=np.diff(a['W'])
 assert np.max(abs(vel))<1
 th=np.r_[0,np.sqrt(1-vel**2).cumsum()]
 def slope(y):
    return np.polyfit(t[ix],np.array(y)[ix],1)[0]
 print(x['name'],'rest time elapsed',th[-1],'avg slope prediction',x['late']['expected'],'moving lapse',slope(th),'v limits',np.min(vel[123:]),np.max(vel[123:]))
 for key in ('phase','point'):
    ratio=slope(np.interp(th,t,b[key]))/slope(b[key])
    print(key,'rest history warped',ratio,'observed',slope(a[key])/slope(b[key]),'difference',slope(a[key])/slope(b[key])-ratio)
