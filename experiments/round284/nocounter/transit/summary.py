import json
for f in ('coarse','middle'):
 d=json.load(open(f+'-comparison.json'))
 print(f,'center',d['0/0'])
 print('relative to original',max(abs(v['primary']/v['reference']-1) for v in d.values()),'relative to strict',max(abs(v['primary']/v['strict']-1) for v in d.values()))
 print('axis',max(abs(d['0/'+b]['primary']/d['1/'+b]['primary']-1) for b in ('8','16','24')))
 for x in ('narrow','paired','eight','rawclock'):
  if x in d['0/0']:print(x,max(abs(v['primary']/v[x]-1) for v in d.values()))
 print('residual',max(v['residual'] for v in d.values()))
