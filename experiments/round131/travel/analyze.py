from pathlib import Path
from collections import Counter
import json
base=json.loads(Path('results.json').read_text());test=json.loads(Path('holdout.json').read_text())
def summary(s):
 for k in (1,3):
  print(len(s),k,'neut,clock counts',Counter((f[k]['neut']==f[k]['target'],f[k]['clock']==f[k]['target'],f[k]['target'] is None)for j,f in s))
  print('interpolation errors',*[max(abs(complex(*f[k][name])-complex(*f[k-1][name]))for j,f in s)for name in ('z','w')])
  print('largest peak',max(f[k]['peak']for j,f in s))
summary(base);summary(test[:-1])
def get(j,rows):return next(f[-1]for i,f in rows if i==j)
for d in [4,8,16,12]:
 for b in [1,2]:
  pairs=[get([d,1,2,b,i,1,.001],test if d==12 else base)for i in (1,-1)]
  print(d,b,pairs[0]['err'],abs(sum(complex(*r['z'])/complex(*r['ref'])for r in pairs)/2-1))
a,b=test[-1];r=get(a,base)
print('initialization',*[abs(complex(*r[k])-complex(*b[-1][k]))for k in ('z','w')],abs(r['lag']-b[-1]['lag']))
