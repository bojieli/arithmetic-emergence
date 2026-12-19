import json
s=json.load(open('scores.json'))
for d in ('40','24','48'):
 for k,rows in s[d].items():
  rel=[v['main'] for v in rows if d!='40' or v['h'] in (0,2,3)]
  print(d,k,len(rel),[sum(v['target']==x for v in rel) for x in (1,0,-1)],'max',max(v['value'] for v in rel),'false',sum(v['fp'] for v in rel),'abstain',sum(v['abstain'] for v in rel))
for q in s['40']['ideal']:
 print('target',q['a'],q['h'],q['active'],q['main']['target'],round(q['main']['value'],8),'no neutral',q['without']['target'],round(q['without']['value'],8),q['without']['fp'])
