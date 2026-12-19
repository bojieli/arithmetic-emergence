from collections import Counter
import json
S=json.load(open('scores.json'))
def totals(rows,kind='blind'):
 return [sum(r[kind][0]==i for r in rows) for i in (1,0,-1)]+[sum(r[kind][i] for r in rows) for i in (1,2,3)]+[sum(r[k] for r in rows) for k in ('wrong','multiple')]
for gain in range(2):
 for no in range(5):
  for mix in ([0,.05,.25,.5] if no==0 else [0]):
   rows=[r for key,v in S.items() if key.startswith(f'{gain}/{no}/') for r in v if r['h']==mix]
   print(gain,no,mix,totals(rows),totals(rows,'center')[:6])
   if no==0 and mix==0:print([(r['d'],r['amp'],r['target'],round(r['target_error'],6)) for r in rows])
print(Counter(t for v in S.values() for r in v if r['h']==0 for t in r['false']))
