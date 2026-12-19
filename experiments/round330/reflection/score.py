from choose import *
s=json.loads(Path('results.json').read_text())
for d,out in s.items():
 ref=r['ref']
 for key in out[ref]:
  a=[]
  for arm in ('forward','even','odd'):
   v=out[ref][key][arm]
   q=[x[key][arm] for k,x in out.items() if k!=ref]
   fp=sum(g['state']==1 for g in q);ab=sum(g['state']==0 for g in q)
   cov=len(q)-ab+(v['state']!=0)
   a.append((v['state'],fp,cov,85-cov,None if v['score'] is None else round(v['score'],8)))
  print(d,key,*a)
