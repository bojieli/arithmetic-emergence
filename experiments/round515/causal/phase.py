import sys
import numpy as np
sys.path.insert(0,'../../round349/causal')
exec(open('../../round349/causal/flux.py').read().split('def test(')[0])
from original import force,D,size
def generate(x,v,fun,phase,T):
    seq=[v,x]
    for t in range(T):
        seq.append(core.G[(phase+t)%4]*seq[-1]+fun(seq[-1])-seq[-2])
    return np.array(seq)
def score(seq,fun):
    peak=0;cnt=0;err=0;blind=0
    for k in range(7,len(seq)-1):
        # If the current center at k is nonzero, estimate from one of k-2,k-4,k-6.
        prev=np.array([seq[k-j]for j in (2,4,6)])
        ind=np.argmax(abs(prev),axis=0)
        active=np.max(abs(prev),axis=0)>1e-13
        if not active.all():raise AssertionError('use neighborhood')
        residual=np.array([seq[k-j-1]+seq[k-j+1]-fun(seq[k-j])for j in (2,4,6)])
        col=np.arange(len(ind))
        x=prev[ind,col]
        h,l=core.G[:2]
        y=residual[ind,col]
        coef=np.where(abs(y-h*x)<abs(y-l*x),h,l)
        coef=np.where(ind==1,coef,h+l-coef)
        new=coef*seq[k]+fun(seq[k])-seq[k-1]
        err=max(err,np.max(abs(new-seq[k+1])))
        peak=max(peak,np.max(abs(new)));cnt+=len(new)
    return cnt,err,peak
def run():
    rng=np.random.default_rng(515)
    a=kernel(4)
    j,w=zip(*a)
    L=521
    idx=(np.arange(L)[:,None]+np.array(j))%L
    def fun(x):
        return (x[idx]*w).sum(1)-.01*abs(x)**2*x
    x=.15*(rng.normal(size=L)+1j*rng.normal(size=L));v=x*exp(.03j)
    for case in ('R349flux','quartic_driven'):
        if case=='quartic_driven':
            # Add oscillating diagonal to R372 for a controlled separate variant.
            x=1+.06*rng.normal(size=size);v=x+.01*rng.normal(size=size)
            def fun(q):return .01*force(q,q[D])
        for phase in range(4):
            z=generate(x,v,fun,phase,32)
            cnt,e,peak=score(z,fun)
            alt=generate(x,v,fun,(phase+1)%4,32)
            wrong=np.max(abs(z[-1]-alt[-1]))
            print(case,phase,'values',cnt,'error',e,'peak',peak,'wrong initial phase',wrong,flush=True)
            assert e<1e-12 and wrong>1e-6
    # Exact algebraic certificate. Two histories phase offsets 0 and 1
    # have g_3=H at the required middle, g_1=g_5=L and differ at g_6.
    # On constants the spatial kernel sums to zero. Divide field by sqrt(H/.01).
    from fractions import Fraction as Rat
    h,l=map(Rat,core.G[:2]);coef=[h,l,l,h]
    def exact(offset):
        u={2:Rat(0),3:Rat(1)}
        def rec(t,d):return coef[(t+offset)%4]*u[t]-h*u[t]**3-u[t-d]
        for t in (2,1):u[t-1]=rec(t,-1)
        for t in (3,4,5,6):u[t+1]=rec(t,1)
        return [u[t]for t in range(8)]
    left,right=exact(0),exact(1)
    assert left[:7]==right[:7] and abs(left[7]-right[7])==(h-l)**2
    print('R349flux kernel sum',sum(w),'seven equal, gap',float(abs(left[7]-right[7]))*sqrt(float(h)/.01))
if __name__=='__main__':run()

# Force use of a neighbor witness when all three at the observed site vanish.
def witness():
    a=kernel(4);j,w=zip(*a);L=521
    idx=(np.arange(L)[:,None]+np.array(j))%L
    def fun(x):return (x[idx]*w).sum(1)-.01*x**3
    # Center at t=1,3,5 cannot depend on the distant perturbation.
    L=1041;idx=(np.arange(L)[:,None]+np.array(j))%L
    # Estimate coefficient from a point in three-hop support.
    x=np.zeros(L);x[4*max(j)+1]=1
    y=generate(x,np.zeros(L),fun,0,7)
    assert all(y[t,0]==0 for t in (1,3,5)) and y[7,0]!=0
    r=3*max(j)
    triples=[(abs(y[t,k]),k,t)for k in range(-r,r+1)for t in (1,3,5)]
    mag,k,t=max(triples)
    g=(y[t+1,k]+y[t-1,k]-fun(y[t])[k])/y[t,k]
    g=min(core.G,key=lambda c:abs(c-g))
    if (7-t)%4:g=core.G[1] if g==core.G[0] else core.G[0]
    assert g==core.G[2]
    print('center',y[7,0],'witness',k,t,mag,'predicted coefficient',g)
witness()
