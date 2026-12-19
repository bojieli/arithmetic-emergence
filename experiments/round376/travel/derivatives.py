import numpy as np,itertools, math
def exact(f,N=160,K=12):
 x,y,z=np.indices((N,5,5)).reshape(3,-1)
 def I(a,b,c):return ((a%N)*5+b%5)*5+c%5
 nbr=[I(x+h,y,z) for h in [1,-1,3,-3]]+[I(x,y+h,z+h*np.array(f)[x%5]) for h in [1,-1]]
 def M(q):return 75*(8*q-sum(q[j] for j in nbr[:4])-2*sum(q[j] for j in nbr[4:]))
 def T(q):return 2*q-np.roll(q,125)-np.roll(q,-125)
 def L(q):
  t=T(q);return M(q)+48*t+4*T(t)
 a=np.zeros(len(x),dtype=object);a[0]=1
 U=[a];V=[a*0];MU=[]
 for k in range(K):
  MU.append(M(U[k]))
  c=sum(math.comb(2*k,2*i)*U[i]*U[k-i] for i in range(k+1))
  b=sum(math.comb(2*k,2*i)*U[i]*MU[k-i] for i in range(k+1))
  U.append(-L(U[k]));V.append(-L(V[k])-M(c)-2*b)
 return [z[0] for z in U],[z[0] for z in V]
for n in [10,160]:
 u,v=exact(range(5),n)
 for f in itertools.permutations(range(1,5)):
  f=(0,)+f;a,b=exact(f,n)
  assert a==u
  first=next((i for i in range(len(b)) if b[i]!=v[i]),None)
  print(n,''.join(map(str,f)),int(all(f[i]==i*f[1]%5 for i in range(5))),first,b[first]-v[first] if first is not None else 0,flush=True)
