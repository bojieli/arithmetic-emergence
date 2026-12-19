from pathlib import Path
import json
D=json.loads(Path('robust.json').read_text());O=json.loads(Path('drift.json').read_text())
assert len(D)==len(O)==168
for key,z in D.items():
 o=O[key]
 assert sum(map(abs,z['w'].values()))<1+1.e-12
 assert z['lower']>2.e-6 and z['lo']<=.25 and z['hi']>=4
 assert abs(o['weight']-z['offset_weight'])<1e-11
 if 'direct' in o:assert o['direct']>=z['lower']-1.e-10
print('minimum',min((z['lower'],key) for key,z in D.items()))
print('gain ratio',max(z['lo'] for z in D.values()),min(z['hi'] for z in D.values()))
for kind in ('absolute','relative'):
 print(kind,'tolerance',min(((v['lower']-2.e-6)/O[key][kind],key) for key,v in D.items() if O[key][kind]>0))
 for delta in (1e-6,5e-6,1e-5,2e-5,5e-5):
  print(delta,min(v['lower']-delta*O[key][kind] for key,v in D.items()))
R=json.loads(Path('reverse.json').read_text())
assert len(R)==336
for key,r in R.items():
 assert sum(map(abs,r['w'].values()))<=1+1e-12
 assert abs(min(r['at_zero'],r['at_one'])-r['lower'])<1.e-12
 if 'direct' in r:assert r['direct']>=r['lower']-1.e-10
for rev in '01':
 print('smaller receiver',rev,'minimum',min((r['lower'],key) for key,r in R.items() if key[0]==rev))
print('critical fractional drift',min(((r['lower']-2.e-6)/r['relative'],key) for key,r in R.items() if r['relative']>0))
for delta in (0.,1.e-6,5.e-6,1.e-5,2.e-5,5.e-5):
 m=min(v['lower']-delta*v['relative'] for v in R.values())
 print('fractional drift',delta,'minimum',m,'required larger gain',1e-6/m if m>2.e-6 else 'inconclusive')
