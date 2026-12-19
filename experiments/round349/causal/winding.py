from order import *
# Unlike the 625-state tests, vary the periodic length of W only.
# The exact axial support of R344's first spatial stage.
offsets=sorted({s*(1-5*j)for j in range(-3,4)for s in (-1,1)}|{5*i for i in range(-3,4)})
def stalls(h):
 L=len(h)
 return [i for i,x in enumerate(h) if all(h[(i+j)%L]!=(x-1)%16 for j in offsets)]
def winding(h):
 return sum(((h[(i+1)%len(h)]-v+1)%16)-1 for i,v in enumerate(h))//16
def trial(L,period,seed):
 h=[i//period%16 for i in range(L)]
 def check():
  assert all((h[(i+j)%L]-v)%16 in (0,1,15)for i,v in enumerate(h)for j in offsets)
 check()
 w=winding(h);rng=random.Random(seed);counts=[0]*L
 for j in range(160):
  order=list(range(L));rng.shuffle(order)
  for i in order:
   if all(h[(i+k)%L]!=(h[i]-1)%16 for k in offsets):
    h[i]=(h[i]+1)%16
    counts[i]+=1
  assert winding(h)==w
 check()
 print('axial',L,period,w,min(counts),max(counts),len(stalls(h)))
 assert w==1 and (min(counts)>0 if L>256 else max(counts)==0)
for k in (16,17,20):trial(16*k,k,349)
# Reduced three-tag example with neighbors one step away.
h=[0,1,2]
assert all(any(h[j]==(h[i]-1)%3 for j in range(3))for i in range(3))
# Uneven consistent initial slice at n=4 with a deliberately delayed region.
rng=random.Random(349);field=lambda:[complex(rng.uniform(-1,1),rng.uniform(-1,1))for _ in range(N)]
x,v=field(),field();rows=[list(w.items())for w in graph(4,points[3])]
ref=plain(rows,x,v)
dist=[10000]*N;dist[0]=0
for _ in range(30):
 dist=[min(dist[i],min(dist[j]+1 for j,c in row))for i,row in enumerate(rows)]
assert max(dist)<16
def initial():
 local=Local(rows,x,v)
 for t in range(max(dist)):
  for i in range(N):
   if t<dist[i]:assert local.event(i,False)
 return local
def recover(seed,erase):
 law=initial();calls=0;counts=dist.copy()
 if erase:law.saved=law.val.copy()
 rng=random.Random(seed)
 for sweep in range(200):
  order=list(range(N));rng.shuffle(order)
  for i in order:
   if counts[i]<32 and law.event(i,False):
    counts[i]+=1;calls+=1
  if min(counts)==32:break
 assert min(counts)==32
 e=max(abs(a-b)for a,b in zip(law.x,ref[7]))
 print('recovered',seed,erase,min(dist),max(dist),calls,sweep,e)
 assert e>1e-8 if erase else e==0
for i in (3491,3492,3493):
 for flag in (False,True):recover(i,flag)
