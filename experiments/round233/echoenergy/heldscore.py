from fit import *
ref=[list(map(float,l.split()))for l in open('henergy.txt')]
hist=[[1]+list(map(float,l.split())) for l in open('hold.txt')]
assert len(hist)==len(ref)==96
rng=random.Random(552)
tests={s:[[1]+[v+rng.gauss(0,s*sqrt(2)/.08)for v in row[1:]]for row in hist] for s in (0,1e-11,1e-9)}
for tol in (1e-6,1e-9):
 w,rank=solve(list(samples(N,True,.5)),tol)
 if tol==1e-6:json.dump(w,open('robust.json','w'))
 for i in (0,48):
  for s,z in tests.items():
   out=evalset(ref[i:i+48],z[i:i+48],w)
   print('even'if not i else 'odd',tol,s,*out)
