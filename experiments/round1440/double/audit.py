from pathlib import Path
import csv
def table(path):
 rows={}
 for r in csv.DictReader(open('../../round'+path)):
  if path.startswith('1367') and int(r['end'])!=15000:continue
  key=r['run'],float(r['h']),float(r['dt']),int(r['pct']),float(r['eps'])
  assert key not in rows
  rows[key]={k:float(v) for k,v in r.items() if v and v not in ['True','False']}
 assert len(rows)==96
 return rows
s,w,p,c,g,d=map(table,['1367/matching/summary.csv','1436/work/work.csv','1437/paths/paths.csv','1438/channels/channels.csv','1439/carrier/carrier.csv','1440/double/double.csv'])
assert all(s.keys()==t.keys() for t in [w,p,c,g,d])
for k in s:
 if k[3]==100:
  for t in [s,w,p,c,g,d]:
   ref=t['1364',*k[1:]]
   assert max(abs(v-ref[j]) for j,v in t[k].items() if j!='run')<1e-9
 assert w[k]['rms']<.001 and max(w[k]['resid'],w[k]['resid_s'])<.01
for run in ['1364','1366']:
 for pct in [50,70,95,100]:
  for eps in [0,.006]:
   a=[]
   for k in sorted(s):
    if (k[0],k[3],k[4])!=(run,pct,eps):continue
    S,W,P,C,G,D=[t[k] for t in (s,w,p,c,g,d)]
    a.append([S['ratio'],S['coherence'],S['drift'],S['absolute'],W['direct'],W['feedback'],W['radial'],P['feedback_alias']/P['feedback_even'],C['varying']/C['total'],(G['plane_low']+G['plane_high'])/G['total'],G['rest_low']/G['total'],D['square_double']/D['total'],D['square_double_alt']/D['total']])
   assert len(a)==3
   print(run,pct,eps,*['%.5g..%.5g'%(min(b),max(b)) for b in zip(*a)])
