from config import *
z={k:json.loads(Path(k+'.json').read_text()) for k in pairs}
def val(k,o,gate=10):return z[k][str(o)+'/'+str(gate)]
for k,d in z.items():
 for key,r in d.items():
  o,gate=map(int,key.split('/'))
  a,b=r['off'],r['on'];diff=r['response']
  assert max(abs(t['closure']) for t in (a,b))<1e-9
  if not o:
   assert abs(a['ratio'])<1e-9 and 'theta' not in diff
   print('standing ratio off/on',gate,a['ratio'],b['ratio'])
   continue
  assert min(o*t['ratio'] for t in (a,b))>.8
  if o==1 and k!='wide':
   q=val(k,-1,gate)
   assert abs(a['ratio']+q['off']['ratio'])<1e-9
   assert abs(1+a['F']/q['off']['F'])<1e-9
   assert diff['theta']<0 and diff['offset']<0
   assert diff['theta']< -abs(q['response']['theta']) and diff['offset']< -abs(q['response']['offset'])
  Y=max(abs(diff['Y'+item]/diff[item]) for item in ('theta','eta','offset'))
  assert Y<.05
  print(k,key,*(v*1e6 for v in (o*diff['theta'],o*diff['eta'],diff['offset'],diff['plus' if o==1 else 'minus'])),Y)
s=json.loads(Path('standing120.json').read_text())['16/10']
for item in ('theta','eta','offset'):
 def y(k,o):return val(k,o)['response'][item]
 t=s['active'][item]-s['off'][item]
 print(item,'d2/3 ratio ±',*(y('d2',o)/y('d3',o) for o in (1,-1)),'small/wide',y('d2',1)/y('wide',1),'wide directional/standing',y('wide',1)/t)
