"""Post hoc reference calibration at the disjoint primary detector and time."""
from run import *
modes=('exact','common','other_b','opposite_b','zero_drive','other_drive','bias1e-7','bias1e-6','bias1e-5','bias1e-4')
out=[]
for profile in (1,2):
 fields={s:data(profile,s) for s in signs}
 for sign in signs:
  d=fields[sign]
  bmag=max(r[0] for (a,b),r in pool(d,67,75,22)[0].items() if a<0 and b>=0)
  tolerance=2e-10/bmag
  stats={}
  for method in modes:
   q={}
   for a,b in pairs:
    z=[]
    for w in range(67,76):
     x=value(d,a,b,22,w)
     def solo(s,k):return value(fields[s],-1,k,22,w)
     y=solo(sign,b)
     if b>=0:
      if method=='common':y=sum(solo(sign,k) for k in range(5))/5
      if method=='other_b':y=solo(sign,(b+1)%5)
      if method=='opposite_b':y=solo(sign,-b%5)
      if method=='zero_drive':y=solo(0,b)
      if method=='other_drive':y=solo(-sign,b)
      if method.startswith('bias'):y*=1+float(method[4:])
     z.append(x-y)
    Q=sum(v*v for v in z)/len(z)
    q[a,b]=(math.sqrt(abs(Q)),3*round(5*cmath.phase(Q)/math.tau)%5,Q)
   stats[method]=measure(q,2e-10)
   stats[method]['null_peak']=max(q[-1,b][0] for b in range(5))
  print(profile,sign,'tol',tolerance,[(k,v['hits'],v['false']) for k,v in stats.items()])
  out.append(dict(profile=profile,sign=sign,tolerance=tolerance,results=stats))
Path('templates.json').write_text(json.dumps(out,indent=1)+'\n')
