from itertools import combinations_with_replacement

def costs(N,k):
 K=N//2
 C={j:0 if j==0 else N for j in range(-K,K+1)}
 for _ in range(K):
    C={j:min([C[j]]+[1+C[(j-i+K)%N-K] for i in (1,-1,k,-k)]) for j in C}
 return C

def quartets(N,k):
 C=costs(N,k)
 q=[(sum(C[x] for x in t),t) for t in combinations_with_replacement(C,4) if sum(t)==N]
 d=min(q)[0]
 return d,[t for e,t in q if d==e]
if __name__=='__main__':
 for N in [11,13,15,17,19]:
    for k in range(1,N//2+1):
        d,q=quartets(N,k)
        print(N,k,d-2,len(q),q[0])
