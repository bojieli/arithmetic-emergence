import json,cmath,math,collections
from pathlib import Path
cfg=json.loads(Path('protocol.json').read_text())
tol=cfg['tolerance']
rows=[]
counts=collections.Counter()
for p in range(cfg['p'][0],cfg['p'][1]+1):
 for r in range(p):
  phase=[cmath.exp(2j*math.pi*i/p) for i in range(p)]
  def move(s,axis,n):
   x,y=s
   if axis==0:return ((x+n)%p,y),1
   return (x,(y+n)%p),phase[r*x*n%p]
  for q in range(1,p+1):
   # Solve transported amplitude constraints on each orbit. No divisibility predicates here.
   owners={}
   basis=[]
   for x in range(p):
    for y in range(p):
     s=(x,y)
     if s in owners:continue
     f={s:1};todo=[s];ok=True
     while todo:
      a=todo.pop()
      for j in range(2):
       b,t=move(a,j,q);v=f[a]*t
       if b in f:ok &= abs(f[b]-v)<tol
       else:f[b]=v;todo.append(b)
     for a in f:owners[a]=len(basis) if ok else None
     if ok:basis.append({k:v/math.sqrt(len(f)) for k,v in f.items()})
   leak=[]
   for f in basis:
    for j in range(2):
     overlaps=collections.defaultdict(complex)
     for a,v in f.items():
      b,t=move(a,j,1);i=owners[b]
      if i is not None:overlaps[i]+=basis[i][b].conjugate()*v*t
     leak.append(1-sum(abs(v)**2 for v in overlaps.values()))
   assert len(basis)==(math.gcd(p,q)**2 if r*q*q%p==0 else 0)
   assert all(abs(l-int(r*q%p!=0))<tol for l in leak)
   label='gapped' if not basis else 'leaks' if max(leak)>.5 else 'preserved'
   counts[label]+=1
   rows.append([p,q,r,len(basis),label,max([abs(l-round(l)) for l in leak] or [0])])
out=dict(counts=counts,columns=['p','q','r','dimension','class','max_error'],cases=rows)
Path('results.json').write_text(json.dumps(out,indent=1))
print(counts,len(rows),max(a[-1] for a in rows))
print([a[:5] for a in rows if a[4]=='leaks' and a[2]==1])
