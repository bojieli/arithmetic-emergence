from order import *
rng=np.random.default_rng(1659)
for _ in range(200):
 A=np.cumsum(rng.uniform(.01,.3,18))
 B=np.cumsum(rng.uniform(.01,.3,20))+rng.uniform(-1,1)
 k=int(rng.integers(2,15))
 best=max((1999*(j-i)-2001*(v-u) for i in range(len(A)) for j in range(i+k,len(A)) for u in range(len(B)) if B[u]<=A[i]-1e-8 for v in range(u+k,len(B)) if B[v]>=A[j]+1e-8),default=None)
 s=search(A,B,k)
 assert (s is None and best is None) or (s and s['excess']==best),(s,best)
