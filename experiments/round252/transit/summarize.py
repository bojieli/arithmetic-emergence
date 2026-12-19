import json
from pathlib import Path
for key in ('coarse','middle','fine'):
 if not Path(key+'-comparison.json').exists():continue
 cmp=json.load(open(key+'-comparison.json'))
 obs=json.load(open(key+'.json'))
 print(key,'settings')
 events=[]
 for tag,v in cmp.items():
  name='angle' if tag[2:]!='0' else 'delay'
  e=v[name]
  events.append(e)
  if tag[0]=='0':
   print(tag,*(round(1.e6*x,7) for x in [e['observed'],e['forecast'],e['observed']-e['change'],e['narrow'],e['rawclock'],v['slow']['observed'],v['slow']['forecast']]),obs['primary'][tag]['residual'])
 print('max rel and change',max(e['relative'] for e in events),max(e['error_change'] for e in events))
 print('window,raw difference',*(max(abs(e[w]/e['observed']-1) for e in events) for w in ('narrow','rawclock')))
 print('xy',max(abs(a['observed']/b['observed']-1) for a,b in zip(events[:4],events[4:])))
 print('max slowrel',max(v['slow']['relative'] for v in cmp.values()))
