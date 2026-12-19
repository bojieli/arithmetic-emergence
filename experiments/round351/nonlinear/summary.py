from config import *
for d in (8,16,32,64,128):
 q=Path(str(d)+'.json')
 if not q.exists():continue
 D=json.loads(q.read_text());print('d',d,'error',D['linear'])
 for carrier in carriers:
  for a in [0.,.01,-.01,'p01',.1,-.1,'p1']:
   M=D['results'][f'{carrier}/{a}']
   def stats(label,i):
    p,tag=min((v[label][i],tag) for tag,v in M.items())
    return [round(1.e6*p,5),tag,sum(v[label][i]<=2.e-6 for v in M.values())]
   print(d,carrier,a,*[stats(label,i) for label,i in [('return',0),('outer',1),('inner',2),('four',2)]])
