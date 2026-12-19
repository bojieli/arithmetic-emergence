from collections import Counter,deque
from pathlib import Path
import json
def components(g):
 seen={};sizes=[]
 for i in g:
  if i in seen:continue
  q=[i];seen[i]=i
  for u in q:
   for j in g[u]:
    if j not in seen:seen[j]=i;q.append(j)
  sizes.append(len(q))
 return seen,sizes
def infer():
 rows=[list(map(int,l.split())) for l in open('edges.txt')]
 v=sorted(set(x for row in rows for x in row[2::2]))
 if min(v)<=0:return 'missing isolated measurement'
 threshold=max(zip(v,v[1:]),key=lambda ab:ab[1]/ab[0])[0]
 G={r[0]:{u for u,w in zip(r[1::2],r[2::2]) if w<=threshold}for r in rows}
 Path('weak.json').write_text(json.dumps([sorted(r) for r in G.values()]))
 out.update(n=len(G),weights=v,components=len(components(G)[1]))
 if any(u not in G[i] for i in G for u in G[i]) or len(set(map(len,G.values())))!=1:return 'irregular'
 def sq(i,j):return sum(len(G[j]&G[k])-1 for k in G[i] if j!=k)
 S={i:{j:sq(i,j) for j in G[i]}for i in G}
 hist=Counter(tuple(sorted(s.values()))for s in S.values())
 out['squares']=str(hist)
 if len(hist)>1:return 'nonuniform'
 if len(set(next(iter(hist))))==1:return 'no distinguished plane'
 H={i:{j for j in s if s[j]==min(s.values())} for i,s in S.items()}
 Z={}
 for i in H:
  cnt=Counter(d for a in H[i] for b in H[a] for c in H[b] for d in H[c])
  Z[i]={u for u,n in cnt.items() if n==4}
 if any(len(s)!=2 for s in Z.values()):return 'ambiguous cycles'
 f,sizes=components(Z)
 if len(set(sizes))!=1:return 'unequal cycles'
 m=sizes[0];out['order']=m
 Q={i:{f[j] for j in G[i]}for i in set(f.values())}
 if any({f[j] for j in G[i]}!=Q[f[i]] or len(Q[f[i]])!=len(G[i])for i in G):return 'invalid quotient'
 def opposite(i,j):
  k,=[v for v in Q[i] if v!=j and Q[v]&Q[j]=={i}]
  return k
 origin=f[0];frame=[]
 for j in sorted(Q[origin],key=lambda j:(j not in {f[x] for x in H[origin]},j)):
  if j not in frame:frame.extend([j,opposite(origin,j)])
 basis={origin:frame}
 q=[origin]
 for i in q:
  for j in Q[i]:
   b=[]
   for k in basis[i]:
    if k==j:u=opposite(j,i)
    elif Q[k]&Q[j]=={i}:u=i
    else:u,=Q[k]&Q[j]-{i}
    b.append(u)
   if j in basis and basis[j]!=b:return 'inconsistent orientation'
   if j not in basis:basis[j]=b;q.append(j)
 T=[[]for _ in frame]
 for i in G:
  loc={f[j]:j for j in G[i]}
  for t,j in zip(T,basis[f[i]]):t.append(loc[j])
 x,X,y,Y,*rest=T
 z=[Y[X[y[x[i]]]]for i in G]
 if any(z[i] not in Z[i] or any(t[z[i]]!=z[t[i]] for t in T) for i in G):return 'not central'
 if any(t[u[i]]!=u[t[i]] for t in rest for u in T for i in G):return 'unexpected commutator'
 Path('moves.json').write_text(json.dumps(T+[z]))
 return 'central'
out={}
out['decision']=infer()
Path('inference.json').write_text(json.dumps(out))
print(out)
