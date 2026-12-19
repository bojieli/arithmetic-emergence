from score import *
G=json.loads(Path('continuum.json').read_text())
S=json.loads(Path('forecast.json').read_text())
for d,a in S.items():
 for j,k in enumerate(carriers):
  e=max(abs(x-y) for t,g in enumerate(G) for u,v in zip(g[j],a[t][j]) for p,q in zip(u,v) for c,r in zip(p,q) for x,y in zip(c,r))
  print('waveform maximum absolute error',d,k,e)
for j,k in enumerate(carriers):
 for label,sites in sets.items():
  Q=[]
  for tag,g in zip(tags[1:],G[1:]):
   peak=[0.,0.,0.]
   for u,v in zip(G[0][j],g[j]):
    for p,q in zip(u,v):
     for col in sites:
      x,y=p[col],q[col];a,b=get(x),get(y)
      peak[0]=max(peak[0],*(abs(c-r) for c,r in zip(a,b)))
      peak[1]=max(peak[1],*(abs(abs(c)-abs(r)) for c,r in zip(a,b)))
      peak[2]=max(peak[2],*(abs(c-r) for c,r in zip(sorted(x),sorted(y))))
   Q.append(peak)
  print('continuum',k,label,*[min(v)*1e6 for v in zip(*Q)])
