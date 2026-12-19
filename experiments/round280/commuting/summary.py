import json
for variant in ('matched','untuned','flat'):
 for d in ('1','2'):
  f=json.load(open(variant+d+'-comparison.json'))
  print(variant,d,'delays',f['0/0']['observed']*1.e6,'ratio',f['0/0']['ratio'],'angles',[(x,round(q['observed']*1.e6,7)) for x,q in f.items() if x[-1]!='0'],'max relative',max(abs(q['ratio']-1) for q in f.values()))
p=json.load(open('prediction.json'));o=json.load(open('original-limit.json'))['r0-.1']['fields']
for variant in ('r1-.1','r2-.1'):
 for k,q in p[variant]['fields'].items():
  v='delay' if k=='0' else 'theta'
  print(variant,k,q['base'][v]*1.e6,q['base'][v]/o[k]['base'][v]-1)
