import random
exec(open('constraint.py').read().split('for n in (4,')[0])
rng=random.Random(33179)
runs=[]
for i in range(48):
 vs=[tuple(rng.uniform(-.6,.6)for j in range(3))for k in range(4)]
 signs=rng.choices([-1,1],k=4)
 runs.append((vs,signs))
for mode in range(4):
 # Match even the two on-shell emitters to the selected curl.
 def same(n,r,p,q,sym=None):
  G=L.metric(n,L.plus(p,q,-1)[1:])
  a,d,v,w=law.raw(n,L.ang(n,p),L.ang(n,q),2 if mode<2 else 0)
  b=w*(den(n,r,p)+den(n,r,q))/4 if mode in (1,2) else 0
  return L.mtx(lambda i,j:a[i][j]/(G[i]*G[j])-b*L.eta[i][j])
 E.F=same
 exec(inspect.getsource(__import__('importlib').reload(E).run).replace('s=(r+1)%3','s=0').replace('[0,1,2]',str([mode])),E.__dict__)
 E.F=same
 E.den=den
 for i,(vs,signs) in enumerate(runs):
  for n in (32,64,128):
   for pol in (-1,0,1):
    gap,err,rows=E.run(n,0,vs,signs,pol)
    for row in rows:print(n,pol,i,0,gap,*row)
