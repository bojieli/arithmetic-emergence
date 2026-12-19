import json
d=json.load(open('results.json'))
def group(sets,tags):
 rows=[r['stats'][tag] for r in sets for tag in tags]
 return [sum(col) for col in list(zip(*rows))[:3]]+[max(row[-1] for row in rows)]
for obs in ('T','all','first'):
 for kind in ['informed','relative','blind','plain']:
  tag=f'{obs}_{kind}'
  print(tag,*[group(d[2:8],[tag+str(x) for x in sl]) for sl in [range(3),[0],[3]]])
for i in range(14,9,-1):print('digits',i,*[group(d[2:8],[f'digits{i}_{x}' for x in sl]) for sl in [range(3),[3]]])
for i in [8,9]:print('missing',i,[group([d[i]],['all_informed'+str(x) for x in sl]) for sl in [range(3),[3]]])
for r in d[:8]:print(r['n'],r['T'],group([r],['T_relative'+str(x) for x in range(3)]),r['firsttime'].get('informed3'))
d=json.load(open('masked.json'))
for name in ['known','paired','fixed']:
 for f in ['T','all','first']:print('masked',f,name,group(d[:7],[f+'_'+name]))
from causal import score
score(json.load(open('causal.json'))[:7])
