"""Python 3.10+ scalar paraxial-vortex interferometer. No external packages."""
import cmath, math, random, json, pathlib, itertools, sys
if not __debug__:raise RuntimeError("Use assertions")
TAU=math.tau
def mode(l,t,w):
    # w=(x+iy)/w0, t=z/zR
    m=abs(l); q=1+1j*t
    return math.sqrt(2**m/math.factorial(m))*(w if l>=0 else w.conjugate())**m*cmath.exp(-abs(w)**2/q)/q**(m+1)
def ring(l,t,n=96,offset=0,r=1.25,phase=1):
    s=math.hypot(1,t)
    return [phase*mode(l,t,s*(offset+r*cmath.exp(1j*TAU*i/n))) for i in range(n)]
def camera(w,rng,sigma):
    frames=[]
    for ref in [1,1j,-1,-1j]:
        frames.append([abs(v+ref)**2+(rng.gauss(0,sigma) if sigma else 0) for v in w])
    return frames
def blind(frames):
    samples=[complex(a-c,b-d)/4 for a,b,c,d in zip(*frames)]
    if min(map(abs,samples))<1e-10:return None
    return round(math.fsum(cmath.phase(b*a.conjugate()) for a,b in zip(samples,samples[1:]+samples[:1]))/TAU)
def pde():
    # i U_t + Laplacian U/4 = 0
    h=0.0002; errors=[]
    for l,t,w in itertools.product(range(-8,9),[-2,-.2,0,.8,2],[1.17+.72j,.62-.2j,-1.91+.79j]):
        v=mode(l,t,w)
        dt=(mode(l,t+h,w)-mode(l,t-h,w))/(2*h)
        lap=sum(mode(l,t,w+e)-v for e in (h,-h,1j*h,-1j*h))/h**2
        errors.append(abs(1j*dt+lap/4))
    assert max(errors)<2e-6
    return dict(samples=len(errors),max_abs_residual=max(errors))
def main():
    rng=random.Random(713257)
    out=dict(python=sys.version.split()[0],pde=pde())
    labels=list(itertools.product(range(-8,9),[-2,-1,0,1,2],range(12)))
    rng.shuffle(labels)
    trials=[]
    for l,t,_ in labels:
        phase=cmath.exp(1j*TAU*rng.random())
        offset=.12*cmath.exp(1j*TAU*rng.random())
        trials.append((l,t,ring(l,t,offset=offset,phase=phase)))
    sweep=[]
    for s in (0,.02,.05,.10,.2,.4):
        truth=[blind(camera(w,rng,s))==l for l,t,w in trials]
        sweep.append(dict(sigma=s,correct=sum(truth),total=len(truth),by_abs_t=[sum(g for g,(_,t,_) in zip(truth,trials) if abs(t)==j) for j in range(3)]))
    out['sweep']=sweep
    assert sweep[0]['correct']==len(labels)
    direct=max(abs(abs(a)**2-abs(b)**2) for l in range(1,9) for t in range(-2,3)
        for a,b in zip(ring(l,t,offset=.1),ring(-l,t,offset=.1)))
    assert direct<1e-12
    out['intensity_max_delta']=direct
    out['outside']=[blind(camera(ring(l,0,offset=2),rng,0)) for l in range(-8,9)]
    assert set(out['outside'])=={0}
    out['alias16']=blind(camera(ring(11,0,n=16),rng,0))
    assert out['alias16']==-5
    # Thin local product, linear sum and phase-only cascades. All read at same plane.
    cases=[]
    for a,b in itertools.product(range(-4,5),repeat=2):
        x,y=ring(a,0),ring(b,0)
        fields=[[u*v for u,v in zip(x,y)], [u+.73*v for u,v in zip(x,y)],
            [u*v/abs(v) for u,v in zip(x,y)]]
        measured=[blind(camera(z,rng,0)) for z in fields]
        cases.append([a,b,*measured])
    out['operations']=cases
    out['hits']=[dict(sum=sum(row[j]==row[0]+row[1] for row in cases),
                       product=sum(row[j]==row[0]*row[1] for row in cases)) for j in (2,3,4)]
    assert out['hits'][0]['sum']==out['hits'][2]['sum']==81
    print({k:v for k,v in out.items() if k!='operations'})
    pathlib.Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__': main()
