from grow import *
from itertools import product
from collections import Counter,deque
import math
# transition from current child incidence signs to parent incidence signs
def rule(c,d):
    signs=tuple(x or s for x,s in zip(d,c))
    count=sum(x!=0 for x in d)
    step=idx[2 if count==2 else 0,0]
    word=tuple(step if s==x else 0 for x,s in zip(d,c))
    return signs,word
def growstar(a,site):
    n=a.shape[1]
    v=[]
    for ax in range(3):
        r=list(site);r[ax]=(r[ax]-1)%n;v.append((a[ax][tuple(r[::-1])],a[ax][tuple(site[::-1])]))
    return np.array(v)
def audit_star():
    a=build(1);b=grow(a)
    for j in product(range(6),repeat=3):
        src=growstar(a,j)
        for d in product([-1,0,1],repeat=3):
            dst=growstar(b,(3*np.array(j)-1+d)%18)
            for sign in [-1,1]:
                u,x=rule([sign]*3,d)
                assert np.all(moves[list(x),src[np.arange(3),(np.array(u)+1)//2]]==dst[:,(sign+1)//2])
    print('verified child star rule')
def marg():
    Q=np.eye(N)*2/3+5*np.eye(N)[idx[0]]/27+4*np.eye(N)[idx[2]]/27
    pi=np.eye(N)[0]
    print('k width TV support max stiffness and compliance spreads',flush=True)
    for j in range(601):
        tv=abs(pi-1/N).sum()/2
        if j in [0,1,2,3,4,5,10,20,50,100,200,300,400,500,600]or .009<tv<.011:
            print(j,f"{3.**j:.6g}",tv,len(np.flatnonzero(pi)),np.ptp(pi@T),np.ptp(pi@(1/T)))
        pi=pi@Q
    vals=np.sort(abs(np.linalg.eigvals(Q)))
    print('marginal spectral moduli',vals[-12:])
def products():
    moveset=[]
    c=(1,1,1)
    for d in product([0,1],repeat=3):
        u,x=rule(c,d);assert u==c;moveset.append(x)
    print('fixed carry updates',moveset)
    print('X count',moveset.count((idx[0,0],0,0)))
    ij=[(1,1,0),(1,0,1),(0,1,1)]
    z=(0,0,0)
    for e,n in zip(ij,[3,3,2]):
        for _ in range(n):z=tuple(moves[list(rule(c,e)[1]),list(z)])
    assert z==(idx[2,0],0,0)
    print('Y single axis synthesized',z)
    seen={0:0};queue=deque([0])
    while queue:
        v=queue.popleft()
        for s,j in [(0,1),(2,8)]:
            w=idx[s,v]
            if w not in seen or seen[w]>seen[v]+j:
                seen[w]=seen[v]+j;queue.append(w)
    print('max weighted cost',len(seen),max(seen.values()))
if __name__=='__main__':audit_star();products();marg()
