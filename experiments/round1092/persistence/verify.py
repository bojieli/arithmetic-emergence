"""Verify completed grid, timing table, arm matching and compact archives."""
import csv
import sys
import numpy as np
from pathlib import Path
def read(name):return list(csv.DictReader(Path(name).open()))
specs=[(tag,h,dt) for tag in 'ABCDE' for h,dt in [('1.25','0.05')]]+[(tag,'1.0','0.05') for tag in 'ACD']+[(tag,'1.25','0.025') for tag in 'AD']
expected={(f,c,h,dt) for f in ['pure','mixed','weak'] for c,h,dt in specs}
def idx(r):return tuple(r[k] for k in ('family','case','h','dt'))
d={idx(r):r for r in read('pairs.csv')}
assert set(d)<=expected
if '--final' in sys.argv:assert set(d)==expected
print('pairs',len(d),'of',len(expected))
for key in ['secondary','stable','local','volume']:
 rs=read(key+'.csv')
 assert len(rs)==len(d) and set(idx(r) for r in rs)==set(d)
for key,n in [('query',2),('lag',6),('causal',6)]:
 rs=read(key+'.csv')
 assert len(rs)==n*len(d) and set(idx(r) for r in rs)==set(d)
for (family,c,h,dt),r in d.items():
 loc=float(r['loc_min'])
 assert int(r['loc_pass'])==(loc>=.8)
 assert int(r['time_pass'])==(int(r['usable']) and abs(float(r['ppm']))<=500)
 for motion in ['rest','motion']:
  p=Path(f'compact/{family}_{motion}_{c}_900_{h}_{dt}.npz')
  a=np.load(p)
  for k in a.files:assert np.isfinite(a[k]).all()
  assert float(r[motion+'_excess'])<0
  assert a['en'].shape==(3,91) and np.all(np.diff(a['en'],axis=0)>0)
  assert a['data'].shape==(2,4,901)
  if c=='B' and motion=='rest':
   b=np.load(str(p).replace('_B_','_A_'))
   for k in b.files:assert np.array_equal(b[k],a[k])
  if dt=='.05':raise ValueError('inconsistent float format')
print('all pairs finite, padded, nested and matching rest identities')
for case in 'ACD':
 for h,dt in [('1.0','0.05'),('1.25','0.025')]:
  trials=[(d[f,c,'1.25','0.05'],r) for (f,c,h1,t1),r in d.items() if (c,h1,t1)==(case,h,dt)]
  if not trials:continue
  print(case,h,dt,'n',len(trials),'max slope and retention shifts',*[max(abs(float(r[k])-float(b[k])) for b,r in trials) for k in ['ppm','loc_min']],'changed gates',[(r['family'],k) for b,r in trials for k in ['loc_pass','time_pass','time100'] if b[k]!=r[k]])
print('stable controller worst error in distance and slope',max(float(r['worst_dist']) for r in read('stable.csv')),max(abs(float(r['original_ppm'])-float(r['track_ppm'])) for r in read('stable.csv')))
print('receiver slack min',min(float(r['s20']) for r in read('stable.csv')))
print('elapsed worker seconds')
for g in [1,2,3,4,5,7]:
 alljobs=[]
 for name in (f'gpu{g}.log',f'extra{g}.log'):
  alljobs.extend([float(s.split()[-1]) for s in open(name) if ' done ' in s])
 if '--final' in sys.argv:assert len(alljobs)==11
 print(g,len(alljobs),round(sum(alljobs),2))
