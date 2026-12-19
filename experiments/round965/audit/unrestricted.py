from shifts import *
from fractions import Fraction as F
from math import lcm,comb
_,states,_=allwalk()
edges={t:transition(states,*t) for t in product(range(2),repeat=3)}
A=lcm(*B)*125*100
mu=sum(A//v*400 for v in B)//125
assert 125*mu==sum(A//v*400 for v in B)
def coeff(q):
    n=len(q)-1;m=11
    y=[0]*m
    z=y.copy();v=y.copy();d=y.copy()
    for r in q[:0:-1]:
        for k in range(m-1,0,-1):y[k]+=r*(2*v[k-1]+r*z[k-1])
        y[0]+=r
        for k in range(m):
            v[k]+=r*z[k]
            d[k]+=r*z[k]+y[k]
        for k in range(1,m):z[k]+=y[k-1]-2*v[k-1]
        z[0]+=1
        for k in range(m):v[k]-=y[k]
    D=[F(v+q[0]*z[k],A**(k+1)) for k,v in enumerate(d)]
    assert D[0]==n*n*F(mu,A)
    e=F(1,2**(n.bit_length()+3))
    assert e*e*D[0]<F(1,5)**2
    assert D[1]>sum(abs(v)*e**(2*k-2) for k,v in enumerate(D) if k>=2)+3200*D[0]**(m+1)*e**(2*m-2)
    assert abs(F.from_float(float(D[0]))-D[0])<D[0]/2**52
    return float(D[0]),float(e)
def run():
    cuts=np.loadtxt('blockcuts.txt',int)
    assert cuts.shape==(125,5)
    for g,(f,*ks) in enumerate(cuts.tolist()):
        resistance=[A//B[mul(p,g)]*400 for p in range(125)]
        imbalance=[v-mu for v in resistance]
        choices={}
        for ab,k in zip(sorted(states),ks):
            x,y=edges[(0,)+ab],edges[(1,)+ab]
            m=next(j for j,(u,v) in enumerate(zip(x[::-1],y[::-1])) if u!=v)
            assert 0<=k<m
            z=sum(v*w for v,w in zip(states[ab],imbalance))
            path=[z]
            for p in x[-m:][::-1]:path.append(path[-1]-imbalance[p])
            choices[ab]=(k,path[k],min(path[1:]),max(path[1:]))
        l=max(v[2] for v in choices.values());h=min(v[3] for v in choices.values())
        assert h>l and (h-l)%100==0
        goal=l+f*((h-l)//100)
        for t,a in edges.items():
            prev=edges[(0,)+t[:2]]
            i,j=t[:2],t[1:]
            k,d,*_=choices[i]
            u,v,*_=choices[j]
            assert u<len(a)
            q=[resistance[p] for p in (prev[-k-1:]+a[:len(a)-u])]
            assert 0<d-goal<q[0] and 0<v-goal<q[-1]
            q[0]=d-goal;q[-1]-=v-goal
            n=len(q)-1
            assert sum(q)==n*mu and n>=125 and n<=1000
            assert min(q)*500>A and max(q)<5*A
            print(n,g,*coeff(q),*(float(F(x,A)) for x in q))
if __name__=='__main__':run()
