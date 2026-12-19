import json,numpy as np
for line in open('snapshot.jsonl'):
 a,rows=json.loads(line)
 if a['NY']!=5 or len(rows)<100 or not a['ynoise']:continue
 assert a['rule']=='orig' and a['pin']==1
 t,e,var=np.array([r[:3] for r in rows]).T
 assert (np.diff(t)==10).all() and np.isfinite(var).all()
 y=np.sqrt(var)
 hit=np.flatnonzero(np.convolve(y>10*y[0],np.ones(51),'valid')==51)
 print(a['out'],t[-1],'first sustained 500',t[hit[0]] if len(hit) else None,'max ratio',round(y.max()/y[0],2))
