import itertools,json,collections
V=list(itertools.combinations(range(8),2));n=len(V)
M=set((i,i+1) for i in range(0,8,2))
def connected(N):
 reached={0}
 for _ in range(n):reached|=set.union(*(N[i] for i in reached))
 return len(reached)==len(N)
def cliques(H):
 sizes=[0]*(len(H)+1)
 def visit(c,k):
  sizes[k]+=1
  while c:
   i=c.pop()
   visit(c&H[i],k+1)
 visit(set(range(n)),0)
 return sizes[:max(i for i,q in enumerate(sizes) if q)+1]
def multiply(a,b):
 return [[sum(t*u for t,u in zip(row,col)) for col in zip(*b)] for row in a]
def power(a,j):
 z=a
 for _ in range(j-1):z=multiply(z,a)
 return z
def layer_graph(H,steps,collapse=False):
 # A normalized fourth/fifth link has every endpoint in the hidden layer.
 def neighborhood(x,y,w,h,z):
  for s in steps:
   for j in (-s,s):
    yield (x+j)%20,y,w,h,z
    yield x,(y+j)%20,w,h,0 if collapse else (z+j*x)%5
    for l in (H[h] if s==1 else range(n)):
     yield x,y,(w+j)%20,l,z
 target=8+56*(len(steps)-1)
 out=[]
 for h in range(n):
  start=(0,0,0,h,0)
  adj=list(neighborhood(*start))
  assert len(adj)==len(set(adj))
  walks=collections.Counter(u for j in adj for u in neighborhood(*j))
  expected={(0,0,0,l,0) for l in range(n) if l!=h and l not in H[h]}
  got={u for u,count in walks.items() if count==target}
  assert got==expected,(steps,h,len(got),len(expected),got^expected)
  off=max(count for u,count in walks.items() if (u[0],u[1],u[2],u[4])!=(0,0,0,0))
  out.append(off)
 return {'collapsed':collapse,'steps':steps,'degree':len(adj),'nonadjacent_count':target,'off_layer_max':max(out)}
def verify(switch):
 H=[{j for j,v in enumerate(V) if i!=j and (bool(set(v)&set(u)) ^ (switch and ((v in M)!=(u in M))))} for i,u in enumerate(V)]
 assert all(len(row)==12 for row in H)
 A=[[int(j in row) for j in range(n)] for row in H]
 assert connected(H) and connected([set(range(n))-{i}-r for i,r in enumerate(H)])
 for i,j in itertools.product(range(n),repeat=2):
  assert A[i][j]==A[j][i]
  assert len(H[i]&H[j])==(12 if i==j else 6 if A[i][j] else 4)
 quotient={}
 for s in (1,4,5):
  P=power(A,s)
  if s>1:assert min(map(min,P))>0
  for root in range(n):
   groups=[{root},H[root],set(range(n))-{root}-H[root]]
   B=[]
   for U in groups:
    rows={tuple(sum(P[i][j] for j in C) for C in groups) for i in U}
    assert len(rows)==1
    B.append(list(rows.pop()))
   assert B==power([[0,12,0],[1,6,5],[0,4,8]],s)
   quotient[s]=B
 return dict(switched=switch,cliques=cliques(H),quotient=quotient,unmarked=[layer_graph(H,v,c) for v in [[1],[1,5],[1,4,5]] for c in (False,True)])
if __name__=='__main__':
 print(json.dumps([verify(False),verify(True)],indent=1))
