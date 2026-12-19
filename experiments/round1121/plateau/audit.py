from pathlib import Path
from csv import DictReader
def get(n):return list(DictReader(open(n+'.csv')))
for name in ('rates','pairs','late_pairs','total_pairs'):
 for r in get(name):
  if name=='rates' and r['h']=='1' and r['dt']=='0.05':continue
  print(name,*[v if k in 'case pair sig h dt a t1 t2'.split() else f'{float(v):.6f}' for k,v in r.items()])
for name in ('local','late_local'):
 for x in 'fsm':
  print(name,x,[min(float(r[q]) for r in get(name) if r['case']==x) for q in ('minamp','minPhase','minE','minQ')])
print('blank',max(float(r['all']) for r in get('blank')))
def pref(r):return (r['pair'],r['sig'])
v={pref(r):float(r['peak']) for r in get('pairs') if (r['h'],r['dt'],r['a'])==('1','0.1','0.001')}
print('prefix', max(abs(v[pref(r)]-float(r['peak'])) for r in get('prefix_pairs')))
