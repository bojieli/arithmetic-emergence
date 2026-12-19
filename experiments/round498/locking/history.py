from event import *
from order import P
from math import sqrt
# Recover g for a single coefficient using an on-shell residual, select nearest real coefficient.
hi,lo=core.G[0],core.G[1]
assert list(core.G)==[hi,lo,lo,hi]
def recover(a,b,c,d,ii,rows):
    y=P(rows,b);z=P(rows,c)
    def nearest(t,u):
        if not u:return None
        return min((hi,lo),key=lambda r:abs(t-r*u))
    return [(nearest(a[i]+c[i]+.04*y[i],b[i]),nearest(b[i]+d[i]+.04*z[i],c[i])) for i in ii]
def test():
    rng=random.Random(349)
    field=lambda:[complex(rng.uniform(-1,1),rng.uniform(-1,1))for _ in range(N)]
    x,v=field(),field()
    rows=[list(w.items())for w in graph(1,points[0])]
    for delta in (0,1e-6,1e-4,.001):
        wrong=n=0;err=0
        for phase in range(4):
            values=[v,x]+plain(rows,x,v,phase)
            for t in range(T-2):
                a,b,c,d=[[u+delta*complex(rng.gauss(0,1),rng.gauss(0,1))for u in s]for s in values[t:t+4]]
                pairs=recover(a,b,c,d,range(N),rows)
                wrong+=sum(u!=core.G[(t+phase)%4] or w!=core.G[(t+phase+1)%4]for u,w in pairs)
                # The next coefficient is the opposite of the first. Supply uncorrupted wave for the forecast to isolate classification error.
                pred=[(hi if u==lo else lo)*m-l-.04*f for (u,w),m,l,f in zip(pairs,values[t+3],values[t+2],P(rows,values[t+3]))]
                err=max(err,max(abs(f-u)for f,u in zip(pred,values[t+4])))
                n+=N
        print('noise',delta,'phase errors',wrong,'of',n,'max held-out error from phase alone',err)
        if delta==0:assert wrong==0 and err==0
    # A three-slice counterexample independent of noise.
    t0=plain(rows,x,v,0);t3=plain(rows,x,v,3)
    assert t0[0]==t3[0] and t0[1]!=t3[1]
    # Four-slice counterexample at a zero crossing of b. Two choices of g0 give no response.
    x=[0j]*N
    t0=plain(rows,x,v,0);t1=plain(rows,x,v,1)
    assert t0[:2]==t1[:2] and t0[2]!=t1[2]
    print('zero crossing held-out ambiguity',max(abs(a-b) for a,b in zip(t0[2],t1[2])))
test()
def universal():
    rng=random.Random(498)
    v=[complex(rng.uniform(-1,1),rng.uniform(-1,1))for _ in range(N)]
    # Place a zero at the second of three observed recurrence centers.
    # First and third coefficients agree between phase 0 and 3. Second differs but multiplies zero.
    for n in (1,4):
        for p in (points[0],points[1],points[3]):
            rows=[list(w.items())for w in graph(n,p)]
            K=max(sum(abs(w)for j,w in row)for row in rows)
            bound=.04*sum(abs(c)*K**i for i,c in enumerate(coefs,1))
            assert bound<min(core.G)
            x=[hi*a-.04*b for a,b in zip(v,P(rows,v))]
            # Specify the exact zero at tick 1 then recur to prevent roundoff.
            a=[0j]*N
            t0=plain(rows,a,v,1);t3=plain(rows,a,v,0)
            assert t0[:2]==t3[:2] and t0[2]!=t3[2]
            vals=[x,v,a]+t0[:3]
            # Recover both bits from the first two nonempty consecutive centers.
            obs=[]
            for i in range(1,5):
                y=P(rows,vals[i]); j=max(range(N),key=lambda j: abs(vals[i][j]))
                if not vals[i][j]:obs.append(None)
                else:obs.append(min((hi,lo),key=lambda g:abs(vals[i+1][j]+vals[i-1][j]+.04*y[j]-g*vals[i][j])))
            possible=[k for k in range(4)if all(g==None or g==core.G[(k+i)%4]for i,g in enumerate(obs))]
            assert possible==[0]
            print('five-slice counterexample and six-slice recovery',n,p,bound,'error',max(abs(a-b)for a,b in zip(t0[2],t3[2])),'phase',possible)
universal()
