from gates import *
assert Path('R306-80.bin').read_bytes()==Path('same.bin').read_bytes()
u=json.loads(Path('R306-80-d3.json').read_text())
print('side 80 d3 off axial/normal',u['10/0']['sums'][0]/u['10/0']['sums'][1])
for tag in ['same','d2','d3','large','wide']:
 n,d=pairs[tag]
 x=json.loads(Path(tag+'-gates.json').read_text())
 g=x['10'];small=x['5']
 print('side',n/(5*d),'d',d,'off flux',g['off']['flux'],'off tilt',g['off']['theta'],'theta eta offset narrowT narrowX',*[1e6*row['response'].get(s,float("nan")) for row,s in [(g,'theta'),(g,'eta'),(g,'offset'),(small,'theta'),(small,'offset')]])
s=json.loads(Path('R272-110.json').read_text())
print('side 110 d2 R272 local and centroid',*[1e6*(s['1/gate'][k]-s['0/gate'][k]) for k in ('local','centroid')])
for L,g in [(120,ref),(130,json.loads(Path('R260-130.json').read_text()))]:
 print('side',L,'d2 angle flow centroid',*[1e6*g['16/10']['response'][s] for s in ('theta','eta','offset')])
