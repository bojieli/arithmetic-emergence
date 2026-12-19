from pathlib import Path
for case in ('60','40','61','41'):
 rows=[s.split() for s in Path('result'+case+'.txt').read_text().splitlines()]
 assert len(rows)==12 and all(r[4]=='True' for r in rows)
 for stride in ['0.5','0.125']:
  for site in '012':
   g=[r for r in rows if r[1]==stride and r[3]==site]
   assert len(g)==2
   print(case,stride,site,all(r[5]=='True' for r in g),*[max(float(r[i]) for r in g) for i in [8,9,10,11]])
