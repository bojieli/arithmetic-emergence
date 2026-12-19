from signals import *
import json
p=[json.loads(s) for s in open('predictions.jsonl')]
keys=[tuple(map(int,k)) for k in rows('key.txt')]
bank,H,large=matrix()
records=rows('record.txt')
pickup=rows('pickup.txt')
check=json.load(open('../../round227/joint/bank.json'))
err=max(distance([1]+y,bank[3,*k],0,120) for k,y in check)
assert err<1e-12
print('R227 stored 3D vs spectral max discrepancy',err)
data={k:(v,p,u)for k,v,p,u in zip(keys,records,p,pickup)}
for title,group in [('main',[(*k,0) for k in cases]),('outside',[(*k,0) for k in omitted]),('moved',[(*k,1)for k in cases if k[0]==2])]:
 print(title)
 for d in D:
  caseset=[k for k in group if k[0]==d]
  if not caseset:continue
  correct=[k for k in caseset if data[k][1]['accepted']==list(k[:4])]
  wrong=[k for k in caseset if data[k][1]['accepted'] and k not in correct]
  means=max(abs(data[k][1]['nominal']-d)for k in caseset)
  print('d',d,'N correct wrong abstain',len(caseset),len(correct),len(wrong),len(caseset)-len(correct)-len(wrong),'axis count max error',means)
  print('nearest correct components',[sum(data[k][1]['best'][i]==k[i] for k in caseset) for i in range(4)],'accepted forecast max',max([data[k][1]['forecast'] for k in correct+wrong] or [None]))
  if title=='main':
   print('largest full discrepancy',max(distance(data[k][0],bank[k[:4]],0,120) for k in caseset))
   print('largest translated discrepancy',max(distance(data[k][2],H[k[:4]],0,120) for k in caseset))
  if title=='moved':
   print('moved accepts by r and W',[(r,w,b) for d,r,w,b,x in correct])
   print('moved false matches',[(k,data[k][1]['best'],data[k][1]['forecast'])for k in wrong][:5])
  if title=='outside':print('min held-out residual',min(data[k][1]['worst']for k in caseset))
for stride in (1,2,4):
 for T in (20,40,80):
  pairs=[(distance(bank[p],bank[q],3,T,stride)/2,p,q)for i,p in enumerate(cases) for q in cases[i+1:]]
  worst=min(pairs)
  m={k:min(e for e,p,q in pairs if k in (p,q)) for k in cases}
  prop=[min(e for e,p,q in pairs if p[i]!=q[i])for i in range(4)]
  print('gap',stride,T,worst,'hits',[sum(x>tol for x in m.values()) for tol in (1e-11,1e-9,1e-7)],'properties',prop)
