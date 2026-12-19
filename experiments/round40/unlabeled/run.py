"""Unaddressed coincidence reads on the round 38 graph. Python 3 stdlib."""
from collections import defaultdict
from pathlib import Path
import math,random,itertools,json
M,P,W,H=10,5,9,.04
T=5
S=H**T
def evolve(X,Y,injections,seed,law=1,gain=.004):
    # A pulse addresses only a visible site. The simulator handles the latent seed.
    # Exact backward light cone of the final observation.
    u={};old={}
    def dist(d,m):return min(d%m,(-d)%m)
    for t in range(T+1):
        for tick,x,y,amp in injections:
            if tick==t:
                x%=M;y%=M
                k=x,y,0,seed(x,y)
                u[k]=u.get(k,0.)+amp
        v=defaultdict(float)
        def put(x,y,w,r,z):
            if dist(x-X,M)+dist(y-Y,M)+dist(w,W)<=T-t:
                v[x%M,y%M,w%W,r%P]+=z
        for i,z in old.items():put(*i,-z)
        for (x,y,w,r),z in u.items():
            if not z:continue
            shift=x%2 if law=='parity' else x*law
            put(x,y,w,r,(1.72+gain*math.log(z*z))*z)
            for d in (-1,1):
                put(x+d,y,w,r,H*z)
                put(x,y+d,w,r+d*shift,H*z)
                put(x,y,w+d,r,H*z)
        old,u=u,v
    return math.fsum(u.get((X%M,Y%M,0,r),0.) for r in range(P))

def source(x,y,length):
    return (T-length,x,y,H**(T-length))
def pattern(a,b,origin=(0,0),direction=1):
    x,y=origin
    # Detector at (x+a,y+b). Translate the probe vertically by b+1.
    X=x+a;Y=y+b
    signal=[source(X,y-1,abs(b+1))]
    refs=[source(X-direction*d,Y-1,d+1) for d in range(5)]
    return X,Y,signal,refs
def mixed(cfg,seed,law=1,gain=.004):
    x,y,f,g=cfg
    def obs(h):return evolve(x,y,h,seed,law,gain)
    return [obs(f+g),obs(f),obs(g)]
def levels():
    return [.008*S*((c+1)*math.log(c+1)-c*math.log(c)) for c in range(5,0,-1)]
def decode(z,reverse=False):
    L=levels()
    if z<L[-1]/2:return None
    d=min(range(5),key=lambda k:abs(z-L[k]))
    return (d if reverse else -d)%5
def contrast(v):return v[0]-v[1]-v[2]
def one_read(raw,reference):
    # Estimate launch duration by its one-front contribution. Include both
    # possible zero-product contrasts without using either operand.
    candidates=[]
    for l in range(4):
        alone=S*sum(1.72+.008*math.log(S/H**j) for j in range(l+1))
        for d,z in enumerate(levels()):
            for weight in ([1,2] if d==0 else [1]):
                candidates.append((abs(raw-reference-alone-weight*z),(-d)%5,l))
    return min(candidates)
def unwrap(label,l):
    allowed=range(-4,5,2) if l in (1,3) else range(-2,3)
    return next(z for z in allowed if z%5==label)
def main():
    rng=random.Random(8393)
    site={(x,y):rng.randrange(5) for x in range(10) for y in range(10)}
    rows=[];samples=[]
    # Single, reusable visible calibration, no test operand supplied.
    X,Y,_,refs=pattern(0,0)
    reference=evolve(X,Y,refs,lambda x,y:3)
    raw_hits=integer_hits=0
    max_error=0
    for mode in ('clean','negative','doubled','reverse','linear','parity','flat','unknown_x','unknown_y','random_site','binary'):
        score=0;abstain=0;vals=[]
        for a,b in itertools.product(range(-2,3),repeat=2):
            k=rng.randrange(P)
            seed=(lambda x,y:site[x,y]) if mode=='random_site' else (lambda x,y:k)
            origin=(1,0) if mode=='unknown_x' else (0,3) if mode=='unknown_y' else (0,0)
            cfg=pattern(a,b,origin,-1 if mode=='reverse' else 1)
            if mode=='binary':
                x,y,f,g=cfg
                cfg=x,y,[source(x,0,abs(b))],[source(0,y,abs(a))]
            law={'negative':-1,'doubled':2,'flat':0,'parity':'parity'}.get(mode,1)
            values=mixed(cfg,seed,law,0 if mode=='linear' else .004)
            v=contrast(values);pred=decode(v,mode=='reverse')
            label=a*b%P
            if mode in ('clean','negative','doubled','reverse','unknown_y','unknown_x'):
                u=(a+origin[0])*b%P
                expected=levels()[(u if mode=='reverse' else -u)%5]*(1+(u==0 and b>=0))
                assert abs(v-expected)<1e-19,(a,b,v,expected)
                assert pred==u
            if mode=='binary':
                pred=0 if v>1e-12 else None
                expected=levels()[-1]*(label==0)
                assert abs(v-expected)<1e-19
            if mode=='clean':
                samples.append((v,label,values[0]))
                err,ans,l=one_read(values[0],reference)
                integer_hits+=unwrap(ans,l)==a*b
                raw_hits+=ans==label;max_error=max(max_error,err)
            if mode=='linear':assert abs(v)<1e-19
            if mode in ('negative','doubled'):assert all(abs(i-j)<1e-19 for i,j in zip(rows[0]['tests'][len(vals)]['raw'],values))
            vals.append(dict(a=a,b=b,raw=values,contrast=v,pred=pred))
            score+=pred==label;abstain+=pred is None
        print(mode,score,abstain)
        rows.append(dict(mode=mode,score=score,abstain=abstain,tests=vals))
    assert raw_hits==integer_hits==25
    paired=unpaired=0
    for x0,a,b in itertools.product(range(5),range(-2,3),range(-2,3)):
        seedval=rng.randrange(5)
        seed=lambda x,y:seedval
        def read(A):
            X,Y,f,g=pattern(A,b,(x0,3))
            return one_read(evolve(X,Y,f+g,seed),reference)[1:]
        u,l=read(a);r,_=read(0)
        unpaired+=u==a*b%5
        paired+=unwrap((u-r)%5,l)==a*b
    assert paired==125
    print(reference,max_error,paired,unpaired)
    noise=[]
    for sd in [1e-11,3e-11,1e-10,3e-10,1e-9]:
        hits=0
        direct=0
        for v,y,z in samples:
            for _ in range(500):
                pred=decode(v+sum(rng.gauss(0,sd) for _ in range(3)))
                hits+=pred==y
                direct+=one_read(z+rng.gauss(0,sd),reference)[1]==y
        noise.append(dict(raw_sigma=sd,hits=hits,single=direct,total=12500))
    print(levels(),noise)
    data=dict(integer_hits=integer_hits,raw_hits=raw_hits,reference=reference,max_fit_error=max_error,origin_paired=paired,origin_unpaired=unpaired,s=S,levels=levels(),cases=rows,noise=noise)
    Path(__file__).with_name('results.json').write_text(json.dumps(data,indent=1)+'\n')
if __name__=='__main__':main()
