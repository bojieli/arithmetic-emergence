from pathlib import Path
import math as m, json, random, statistics as st
root=Path(__file__).resolve().parent
runs=json.load(open(root/'input.json'))
def wrap(x):return m.remainder(x,m.tau)
def unwrap(p):
    u=[0.]
    for a,b in zip(p,p[1:]):
        assert abs(wrap(b-a))<1.
        u.append(u[-1]+wrap(b-a))
    return u
def slope(p):
    assert len(p)==21
    return sum((j-10)*x for j,x in enumerate(p))/385
def solve(w,y,T):
    # Exact minimum on every wrap-free interval via sorted breakpoints.
    breaks=[0,T]
    for a,b in zip(w,y):
        j=0
        while (b+(2*j+1)*m.pi)/a<T:
            breaks.append((b+(2*j+1)*m.pi)/a);j+=1
    breaks.sort()
    best=(m.inf,None);norm=w[0]**2+w[1]**2
    for lo,hi in zip(breaks,breaks[1:]):
        x=(lo+hi)*.5
        t=min(hi,max(lo,x+(w[0]*wrap(y[0]-x*w[0])+w[1]*wrap(y[1]-x*w[1]))/norm))
        best=min(best,(m.hypot(wrap(y[0]-t*w[0]),wrap(y[1]-t*w[1])),t))
    return best
def windows(p):
    return [slope(q[:21]) for q in p],[slope(q[-21:]) for q in p]
def proper(x):
    return sum(.5*m.sqrt(1-(2*(a-b))**2) for a,b in zip(x,x[1:]))
def grid(r,n):
    solo,both=([unwrap(q) for q in r[label][:2]] for label in ['solo','both'])
    w,u=windows(solo);pre,post=windows(both)
    d=[b[-1]-a[-1] for a,b in zip(solo,both)]
    dt=[z/v for z,v in zip(d,w)]
    proj=sum(z*v for z,v in zip(d,w))/sum(v*v for v in w)
    perp=(w[1]*d[0]-w[0]*d[1])/m.hypot(*w)
    integral=[proper(r['both'][2+i])-proper(r['solo'][2+i]) for i in range(2)]
    return dict(n=n,solo_pre=w,solo_post=u,pre=pre,post=post,phases=d,single_offsets=dt,offset=proj,perpendicular=perp,
        kinematic_proper=integral,kinematic_phase=[x*m.sqrt(1.3+4*n**4*m.sin(m.pi*j/(12*n*n))**2) for j,x in enumerate(integral)],
        endpoint={key:solve(w,[wrap(row[-1]-row[0]) for row in r[key][:2]],50.) for key in ['solo','both']})
grids=[grid(r,n) for n,r in enumerate(runs,1)]
for g in grids:print(g)
r=runs[-1]; w=grids[-1]['solo_pre']
aliases=[]
for i in range(1,18):
    j=round(i*w[1]/w[0])
    t=m.tau*(i*w[0]+j*w[1])/(w[0]**2+w[1]**2)
    aliases.append(dict(cycles=[i,j],T=t,norm=m.hypot(w[0]*t-m.tau*i,w[1]*t-m.tau*j)))
print(min(aliases,key=lambda x:x['norm']))
def trial(a,b,w,sigma,T,label,correction=(0.,0.)):
    rng=random.Random(41276)
    samples=[]
    for i in a:
        for j in b:
            if j<=i:continue
            for _ in range(16 if sigma else 1):
                y=[wrap(p[j]-p[i]+rng.gauss(0,sigma)-c) for p,c in zip(r[label][:2],correction)]
                residual,d=solve(w,y,T)
                err=d-(j-i)/2
                samples.append((err,residual))
    valid=[x for x,z in samples if abs(x)<m.pi/w[0]]
    return dict(label=label,sigma=sigma,ceiling=T,first=a.start*.5,last=(b.stop-1)*.5,n=len(samples),hit=len(valid)/len(samples),
        good_bias=st.mean(valid) if valid else None,good_rms=m.sqrt(st.mean(x*x for x in valid)) if valid else None,
        flagged=sum(z>3*sigma for _,z in samples)/len(samples) if sigma else None,peak_abs=max(abs(x) for x,z in samples))
pre=range(0,21);post=range(76,97)
sweeps=[]
for key in ['solo','both']:
    for a,b in [(pre,pre),(post,post),(pre,post)]:
        for T in [50.,120.] if a!=b else [50.]:
            for sigma in (0,.01,.05):
                d=trial(a,b,w,sigma,T,key)
                sweeps.append(d);print(d)
for label in ('solo','both'):
    assert all(x['hit']==1 for x in sweeps if x['label']==label and x['ceiling']==50. and x['sigma']==0)
corrected=[dict(train_grid=g["n"],**trial(pre,post,w,.01,T,"both",g["phases"])) for g in grids[:3] for T in (50.,120.)]
print(corrected)
out=dict(corrected=corrected,grids=grids,sweeps=sweeps,nearest=min(aliases,key=lambda x:x['norm']))
(root/'results.json').write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
