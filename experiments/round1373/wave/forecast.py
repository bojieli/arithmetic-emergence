import csv,collections
from pathlib import Path
def forecast(rows,output):
 groups=collections.defaultdict(dict)
 for r in rows:
  if r['eps']!=.006:continue
  key=(r.get('beta',1),r['h'],r['dt'],r['seed'],r['noise'])
  assert r['pulse'] not in groups[key]
  groups[key][r['pulse']]=r
 out=[]
 for key,g in sorted(groups.items()):
  assert set(g)=={0,.002,-.002,.02,-.02}
  for sign in (1,-1):
   x=dict(zip(['beta','h','dt','seed','noise'],key))
   r=g[sign*.02]
   x.update(sign=sign,weak_both=all(g[t]['primary'] for t in (.002,-.002)),primary=r['primary'],offsetok=r['offsetok'],pass1200=r['pass1200'])
   for k in ['shift0','shift1','shiftpair']:
    p,m,y=[g[t][k] for t in [.002,-.002,sign*.02]]
    x[k]=y
    if None in (p,m,y):x['pred_'+k]=x['err_'+k]=None
    else:
     x['pred_'+k]=sign*5*(p-m)+50*(p+m)
     x['err_'+k]=abs(x['pred_'+k]-y)
   out.append(x)
 if out:
  with open(output,'w') as f:
   w=csv.DictWriter(f,out[0]);w.writeheader();w.writerows(out)
  for x in out:
   if x['beta']==.5 and x['noise']==1e-6:print('forecast',x)
