"""Rotor extensions and spectral tests. Standard library only."""
import json,math,itertools
from pathlib import Path
from math import sin,pi,cos,sqrt,log2,exp,acos
from functools import lru_cache
from collections import deque,Counter

def walk(s,g,m,p):
    v,j,z=s
    d=1 if g.isupper() else -1
    if g in 'Rr':
        return v,(j+d)%(m*p),z
    i=j%m
    return v[:i]+(v[i]+d,)+v[i+1:],j,(z-d*j)%p

def comm(v,j,z,a,b,m,p,derived):
    s=(v,j,z)
    A=('A' if a>=0 else 'a')*abs(a)
    B=('R' if b>=0 else 'r')*abs(b)
    if derived:B=B*m
    for c in A+B+A.swapcase()+B.swapcase():s=walk(s,c,m,p)
    return s

def bfs(m,p,limit):
    frontier={((0,)*m,0,0)};seen=frontier
    n=[1]
    for _ in range(limit):
        new={walk(s,g,m,p) for s in frontier for g in 'AaRr'}
        frontier=new-seen;seen=seen|frontier;n.append(len(seen))
    return n

def base_terms(m):
    q=deque([(1,0)]);D={q[0]:0}
    while q:
        mask,h=q.popleft()
        for k in [(h+1)%m,(h-1)%m]:
            s=(mask|(1<<k),k)
            if s not in D:D[s]=1+D[mask,h];q.append(s)
    return Counter((s.bit_count(),min(t for (mask,j),t in D.items() if j==h and s&mask==s)) for s in range(2**m) for h in range(m))

def volume(r,T):
    return sum(a*2**k*math.comb(r-t,k) for (k,t),a in T.items() if r>=k+t)

def lowest(k):
    # Analytic eigenvalue of the lowest rotor band for m=1,2,3.
    v=[4*sin(x/2)**2 for x in k]
    if len(k)==1:return v[0]
    if len(k)==2:return sum(v)/2+2-math.hypot(2,(v[0]-v[1])/2)
    a,b,c=[x-sum(v)/3 for x in v]
    d=sqrt(1+(a*a+b*b+c*c)/6)
    arg=max(-1.,min(1.,(a*b*c-a-b-c-2)/(2*d**3)))
    return sum(v)/3+2+2*d*cos(acos(arg)/3+2*pi/3)

def heat(m,N,p,times):
    # Integral via symmetric quadrature meshes on the lowest Bloch band
    vals=[0.]*len(times)
    for k in itertools.combinations_with_replacement(range(N//2+1),m):
        mult=math.factorial(m)
        for h,num in Counter(k).items():
            mult//=math.factorial(num)
            if h!=0 and h!=N//2:mult*=2**num
        lam=lowest([2*pi*i/N for i in k])
        for j,t in enumerate(times):vals[j]+=mult*exp(-t*lam)
    return [x/N**m/(m*p*p) for x in vals]

def main():
    p=5;data={}
    for m in (1,2,3,4,6):
        counts=bfs(m,p,10);T=base_terms(m)
        assert bfs(m,1,10)==[volume(i,T) for i in range(11)]
        # Short correction: shift by m turns then add commutator power.
        K=(p//2)*(3*m+2)
        assert all(volume(r-K,T)*p*p<=n<=volume(r,T)*p*p for r,n in enumerate(counts))
        bounds={}
        for r in [256,4096,65536]:
            bounds[r]=[log2(volume(2*r-K,T)/volume(r,T)),log2(volume(2*r,T)/volume(r-K,T))]
        trials=0
        for j in range(m*p):
            v=tuple(range(m))
            for a,b in itertools.product(range(-6,7),repeat=2):
                x,h,z=comm(v,j,3,a,b,m,p,True)
                assert (x,h,z)==(v,j,(3+a*b*m)%p)
                x,h,z=comm(v,j,3,a,b,m,p,False)
                assert z==(3+a*b)%p and h==j
                trials+=1
        row=dict(counts=counts,bounds=bounds,K=K,checks_per_type=trials)
        print(m,counts[-1],bounds[65536])
        if m<=3:
            # Choose a second instrument with p=2 for m=1,3 and p=3 for m=2.
            q=3 if m==2 else 2
            t=[128,256,512]
            hs={}
            for N in [96,192,256]:
                a=heat(m,N,q,t)
                hs[N]=dict(return_low=a,dims=[2*log2(a[j]/a[j+1]) for j in [0,1]])
            waves=[]
            for r in [.1,.05,.025]:
                a=lowest([r]+[0]*(m-1));d=lowest([r/sqrt(m)]*m)
                assert abs(d-4*sin(r/(2*sqrt(m)))**2)<1e-13
                waves.append([r,sqrt(a)/(2*r),sqrt(d)/(2*r)])
            gap=min(4*sin(pi/(q*m))**2,(2*sin(pi/q))**2/(4*(1+m*m)))
            row.update(q=q,heat=hs,waves=waves,gap=gap)
            print(q,hs,waves[-1],gap)
        data[m]=row
    data['resonance_control']=[comm((0,)*5,0,0,a,1,5,5,True)[2] for a in range(5)]
    assert data['resonance_control']==[0]*5
    Path('results.json').write_text(json.dumps(data,indent=2)+'\n')
if __name__=='__main__':main()
