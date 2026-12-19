from choose import *
z=json.loads(Path('results.json').read_text())
d=json.loads(Path('design.json').read_text())
print('threshold',d['threshold'])
for k,w in z.items():
 print(k,'inverse',w['inverse'],'inverse prediction',w['inverse_prediction'],'direct',w['noise'],'inverse error',w['reconstruction'])
 for name,t in w['score'].items():
  v=t['residual']
  fp=sum(r['classes'][tag] for tag in tags if (v[tag]<=d['threshold'])!=(tag==r['ref']))
  assert fp==t['errors']
  margin=min(d['threshold']-v[r['ref']],min(x for tag,x in v.items() if tag!=r['ref'])-d['threshold'])
  assert abs(margin-t['margin'])<1.e-10
  print(name,fp,v[r['ref']],v['mimic'],margin,max(0,margin/w['noise']))
