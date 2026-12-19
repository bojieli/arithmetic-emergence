from estimator import transform,comb
import hashlib,json
from pathlib import Path
exec(Path('analyze.py').read_text().split('def run(')[0])
def infer(X,h):
 x=X[:,1];c=x[8:-8]
 a=np.zeros_like(c)
 for k in range(1,9):
  w=(-1)**(k+1)*2*comb(16,8+k)/(k*k*comb(16,8)*.25)
  a+=w*(x[8+k:len(x)-8+k]-c+(x[8-k:len(x)-8-k]-c))
 U,apply,inv=transform(c,1.)
 weights=(1-(np.arange(-6,7)/6)**2)**6
 weights/=weights.sum()
 def avg(x):return np.lib.stride_tricks.sliding_window_view(x,13,axis=0)@weights
 left=(10-h)*(X[8:-8,0]-c)/(10*h*h)
 right=(10+h)*(X[8:-8,2]-c)/(10*h*h)
 D,Y,L,R=map(avg,[U,4*U+16*inv(a),16*inv(left),16*inv(right)])
 coef,_,rank,_=np.linalg.lstsq(D,np.column_stack((Y,L,R)),rcond=3e-6)
 cy,cl,cr=np.hsplit(coef,3)
 y,l,r=Y-D@cy,L-D@cl,R-D@cr
 def slopes(y,l,r):
  z=np.stack([l,r],axis=2).transpose(1,0,2)
  return (np.linalg.pinv(z,rcond=1e-9)@y.T[:,:,None])[:,:,0]
 b=slopes(y,l,r)
 g=cy-cl*b[:,0]-cr*b[:,1]
 g=(g+g.T)*.5
 np.fill_diagonal(g,-np.inf)
 order=np.argsort(g,axis=0)[::-1]
 g=np.zeros_like(g)
 for j in range(125):
  ids=order[:8,j]
  v=np.column_stack([D[:,ids],L[:,j],R[:,j]])
  g[ids,j]=np.linalg.lstsq(v,Y[:,j],rcond=3e-6)[0][:-2]
 g=.5*(g+g.T)
 np.fill_diagonal(g,-np.inf)
 order=np.argsort(g,axis=0)[::-1]
 s=np.take_along_axis(g,order,axis=0)
 gap=float(np.min(s[3]-s[4]))
 edges=np.zeros_like(g,dtype=bool)
 np.put_along_axis(edges,order[:4],True,axis=0)
 local=slopes(avg(a-apply(U@edges-4*U)/16),avg(left),avg(right))
 return edges,local,gap,bool(gap>=.1 and np.array_equal(edges,edges.T) and local.min()>0),int(rank)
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
def sample(name):
 run=int(Path.cwd().name[2:])
 shape={1760:(19201,5,388),1762:(9601,5,388),1764:(9601,10,763)}[run]
 a=np.memmap(Path(name).with_suffix('.raw'),dtype='<f8',mode='r',shape=shape)
 h=float(name.split('_')[1]);seed=int(Path(name).stem.split('_')[-1])
 rng=np.random.default_rng(seed+176100)
 perm=rng.permutation(125)
 out=[]
 for arm in range(shape[1]):
  x=a[:2401,arm,13:388].reshape(-1,3,125)[:,:,perm]
  for noise in [0.,1e-6]:
   g,b,gap,ok,rank=infer(x+rng.uniform(-noise,noise,x.shape),h)
   mapping=recover(g) if ok else None
   exact=bool(np.array_equal(g,truth[np.ix_(perm,perm)]))
   out.append(dict(arm=arm,noise=noise,exact=exact,accepted=ok,mapping=mapping))
 return hashlib.sha256(a).hexdigest(),out
print(json.dumps({n:sample(n) for n in names},allow_nan=False))
