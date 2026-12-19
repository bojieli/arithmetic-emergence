import json,pathlib
batches=[json.loads(f.read_text())['rows'] for f in sorted(pathlib.Path('results').glob('*/*.out'))]
print(len(batches),'of 24 batches')
assert len({(a[0]['seed'],a[0]['h'],a[0]['dt']) for a in batches})==len(batches)
for h,d in [(1,.125),(1,.0625),(.5,.0625)]:
 for noise in (1e-6,1e-5):
  groups=[[r for r in a if r['noise']==noise] for a in batches if (a[0]['h'],a[0]['dt'])==(h,d)]
  if not groups:continue
  assert all({r['arm'] for r in a}==set(range(5)) and len(a)==5 for a in groups)
  print(h,d,noise,len(groups),'all valid, pass',*[sum(all(r[k] for r in a) for a in groups) for k in ('valid','passed')])
  for i in range(5):
   b=[r for a in groups for r in a if r['arm']==i and r['valid']]
   if b:print(i,len(b),sum(r['passed'] for r in b),'max gap, lattice and continuum ppm',max(r['gap'] for r in b),*[max(max(r[k]) for r in b) for k in ('32','120','1200','continuum32','continuum120','continuum1200')])
  print('absolute passes F G',*[sum(all(r['valid'] and r['absolute']<=.05 for r in a if r['arm'] in arms) for a in groups) for arms in [(0,1,2),(0,3,4)]])
  print('odd below quarter',sum('odd' in a[0] and a[0]['odd']['ratio']<.25 for a in groups))
  for a in groups:
   f,g=[(a[j]['launch']+a[j+1]['launch'])/2-a[0]['launch'] for j in [1,3]]
   print(a[0]['seed'],'energy ratio',g/f,'odd even',a[0].get('odd'),a[0].get('even'))
wide={}
for f in pathlib.Path('../../round1617/moment/results').glob('*/*.out'):
 for r in json.loads(f.read_text())['rows']:
  if r['arm']==0:wide[r['seed'],r['h'],r['dt'],r['noise']]=r
for batch in batches:
 for row in batch:
  if row['arm']:continue
  key=row['seed'],row['h'],row['dt'],row['noise']
  ref=wide.get(key)
  if not ref or any('odd' not in r for r in (row,ref)):
   print('unpaired',key)
   continue
  assert row['launch']==ref['launch']
  for parity in ('odd','even'):
   a,b=row[parity],ref[parity]
   rel=a['ratio']/b['ratio']
   print('matched',key,parity,a['F'][0]/b['F'][0],a['G'][0]/b['G'][0],rel,.125<=rel<=.5)
