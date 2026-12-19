"""Two reversible generators and an internal rotor. Python 3.10+, no dependencies."""
from collections import deque, Counter
from math import comb, factorial, log2, sin, cos, pi, sqrt
from pathlib import Path
import json

def words(m,limit):
    # Direct BFS. Lamp state is the signed histogram of edits to rotor states.
    zero=((0,)*m,0); front=seen={zero}
    counts=[1]
    for _ in range(limit):
        nxt=set()
        for v,h in front:
            for d in (-1,1):
                nxt.add((v,(h+d)%m))
                nxt.add((v[:h]+(v[h]+d,)+v[h+1:],h))
        front=nxt-seen
        seen=seen|front
        counts.append(len(seen))
    return counts

def travel(m):
    # Shortest rotor path visiting at least a designated subset and ending at h.
    d={(1,0):0}
    q=deque(d)
    while q:
        mask,h=q.popleft()
        for g in ((h+1)%m,(h-1)%m):
            st=(mask|(1<<g),g)
            if st not in d:
                d[st]=d[(mask,h)]+1;q.append(st)
    terms=Counter()
    for h in range(m):
        t=[d.get((mask,h),100*m) for mask in range(1<<m)]
        for j in range(m):
            for mask in range(1<<m):t[mask]=min(t[mask],t[mask|(1<<j)])
        for mask,cost in enumerate(t):
            assert cost<=2*m
            terms[mask.bit_count(),cost]+=1
    return terms

def volume(r,terms):
    return sum(cnt*(1<<k)*comb(r-c,k) for (k,c),cnt in terms.items() if r>=c+k)

def ground(m,mom):
    # Cyclic rotor Laplacian with Fourier lamp potential. Jacobi rotations.
    H=[[0.]*m for _ in range(m)]
    for i in range(m):
        H[i][i]=2+4*sin(mom[i]/2)**2
        for d in (-1,1):H[i][(i+d)%m]-=1
    if m==1:return H[0][0]
    for _ in range(100*m*m):
        x,i,j=max((abs(H[i][j]),i,j) for i in range(m) for j in range(i))
        if x<1e-15:return min(H[k][k] for k in range(m))
        v=H[i][j]
        t=(H[j][j]-H[i][i])/(2*v)
        t=(1 if t>=0 else -1)/(abs(t)+sqrt(1+t*t))
        c=1/sqrt(1+t*t);s=t*c
        for k in range(m):
            if k!=i and k!=j:
                a,b=H[i][k],H[j][k]
                H[i][k]=H[k][i]=a*c-b*s
                H[j][k]=H[k][j]=a*s+b*c
        H[i][i]-=t*v;H[j][j]+=t*v
        H[i][j]=H[j][i]=0.
    raise RuntimeError('Jacobi did not converge')

def main():
    out={}
    for m in (1,2,3,4,5,6,8,10):
        terms=travel(m)
        counts=words(m,11)
        assert all(v==volume(i,terms) for i,v in enumerate(counts))
        growth={}
        for r in (8,32,128,512,2048,8192,32768):
            v=volume(r,terms)
            growth[r]=[v,log2(volume(2*r,terms)/v),v*factorial(m)/(m*(2*r)**m)]
        assert abs(growth[32768][1]-m)<.004
        waves=[]
        for r in [.1,.05,.025,.0125]:
            a=ground(m,[r]+[0.]*(m-1)); b=ground(m,[r/sqrt(m)]*m)
            assert abs(b-4*sin(r/(2*sqrt(m)))**2)<1e-13
            waves.append([r,a,b,sqrt(a)/(2*r),sqrt(b)/(2*r),(b-a)/r**4])
        contrast=(m*m+m-2)/(12*m*m)
        assert abs(waves[-1][-1]-contrast)<.0001
        out[m]=dict(direct_counts=counts,growth=growth,waves=waves,
                    speed=1/(2*sqrt(m)),quartic_contrast=contrast)
        print(m,counts[-1],*(round(v[1],5) for v in growth.values()),waves[-1][-1])
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
