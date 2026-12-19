def recover(g):
 # Return an explicit coordinate certificate, or abstain on a mismatch.
 import numpy as np
 if g.shape!=(125,125) or not np.array_equal(g,g.T) or g.diagonal().any() or not np.all(g.sum(1)==4):return None
 nb=[set(map(int,np.flatnonzero(r))) for r in g]
 cycles=[]
 def visit(path):
  if len(path)==5:
   if path[-1] in nb[path[0]] and path[1]<path[-1]:cycles.append(path)
   return
  for j in sorted(nb[path[-1]]):
   if j>path[0] and j not in path:visit(path+[j])
 for i in range(125):visit([i])
 if len(cycles)!=50:return None
 through=[{k for k,c in enumerate(cycles) if i in c} for i in range(125)]
 if any(len(t)!=2 for t in through):return None
 inc=[set.union(*(through[i] for i in c))-{k} for k,c in enumerate(cycles)]
 if any(len(t)!=5 for t in inc):return None
 def classes(k):
  return frozenset(i for i in range(50) if i==k or not (inc[i]&inc[k]))
 # Two cycles of one color are parallel iff they share no transverse cycle.
 colors={0:0};todo=[0]
 while todo:
  k=todo.pop()
  for j in inc[k]:
   if j not in colors:colors[j]=1-colors[k];todo.append(j)
   elif colors[j]==colors[k]:return None
 if len(colors)!=50:return None
 parallel=[frozenset(j for j in classes(k) if colors[k]==colors[j]) for k in range(50)]
 if any(len(q)!=5 for q in parallel):return None
 point,line=sorted(through[0])
 def order(k):
  c=cycles[k];a=c.index(0)
  return [next(iter(through[c[(a+j)%5]]-{k})) for j in range(5)]
 xs,ys=order(point),order(line)
 X={parallel[k]:i for i,k in enumerate(xs)}
 Y={parallel[k]:i for i,k in enumerate(ys)}
 if len(X)!=5 or len(Y)!=5:return None
 Z={}
 for i,p in enumerate(ys):
  slope1=inc[p]&parallel[xs[1]]
  if len(slope1)!=1:return None
  on_axis=inc[next(iter(slope1))]&parallel[point]
  if len(on_axis)!=1:return None
  flat=inc[next(iter(on_axis))]&parallel[line]
  if len(flat)!=1:return None
  Z[next(iter(flat))]=(-i)%5
 if len(Z)!=5:return None
 coords=[]
 for t in through:
  p,l=sorted(t,key=lambda k:colors[k]!=colors[point])
  flat=inc[p]&parallel[line]
  if len(flat)!=1 or parallel[l] not in X or parallel[p] not in Y:return None
  coords.append((X[parallel[l]],Y[parallel[p]],Z[next(iter(flat))]))
 if len(set(coords))!=125:return None
 for i,(x,y,z) in enumerate(coords):
  expected={((x+d)%5,y,z) for d in [-1,1]}|{(x,(y+d)%5,(z+x*d)%5) for d in [-1,1]}
  if expected!={coords[k] for k in nb[i]}:return None
 return coords
