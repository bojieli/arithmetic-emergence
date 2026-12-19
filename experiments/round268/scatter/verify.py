from run import *
a,b=[json.loads(Path(x+'.json').read_text())for x in ['results','full']]
assert len(a)==len(b)==384
assert all(x['data'] and max(x['data'][k]for k in ['energy','matching','ident','div'])<1e-9 for x in a)
assert all(x['div']<1e-6 for x in b)
for n in [8,32,128,512]:
 X=[r for r in a if r['n']==n]
 Y=[r for r in b if r['n']==n]
 assert len(X)==len(Y)==96
 for j in range(3):
  v=[x['data']['physical'][j]for x in X]
  print(n,j,'smooth max error, frame shift',max(map(abs,v)),max(abs(t-v[i-i%4])for i,t in enumerate(v)))
 if n==512:
  assert max(abs(x['data']['physical'][1])for x in X)<.001
  assert max(y['errors'][3]for y in Y)<.001
  for j in range(3):assert max(y['errors'][j]for y in Y)>1
