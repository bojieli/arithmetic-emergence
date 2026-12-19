from pathlib import Path
import math as m,json,random
rng=random.Random(8731)
def trial(M,h,weights,j,v):
    # Neutral symbol P_h(t)=sum_l weights_l 2(1-cos(lq))/l², t=2(1-cos q)
    # lift to full spectrum using t=K h²/3 and F=3P/h², t in [0,4]
    # normalized to F'(0)=1. Effective radius M.
    def F(K):
        q=2*m.asin(h*m.sqrt(K/12))
        val=sum(w*(2*m.sin(l*q/2)/l)**2 for l,w in enumerate(weights,1))
        d=sum(w*m.sin(l*q)/(l*m.sin(q)) for l,w in enumerate(weights,1))
        return 3*val/h**2,d
    lam=m.pi*j/6
    def disp(k):
        val,d=F(lam+(2*m.sin(k*h/2)/h)**2)
        return m.sqrt(val),d*m.sin(k*h)/(h*m.sqrt(val))
    lo=0.;hi=2*m.sqrt(lam)
    if disp(hi)[1]<v:return None
    for _ in range(55):
        k=(lo+hi)/2
        if disp(k)[1]<v:lo=k
        else:hi=k
    w,g=disp(k)
    rate=(w-v*k)/disp(0)[0]
    return abs(rate-m.sqrt(1-v*v))
rows=[]
for h in [1/16,1/32,1/64,1/128,1/256]:
    ww=[]
    for M in (1,2,4,8):
        for t in range(10):
            w=[rng.random() for _ in range(M)] if t else [0]*(M-1)+[1]
            w=[a/sum(w) for a in w]
            for j in range(1,7):
                for v in (.3,.6):
                    ww.append(trial(M,h,w,j,v))
    rows.append(dict(h=h,worst=max(x for x in ww if x is not None),cases=len(ww),missing=ww.count(None)))
print(rows)
assert all(r['missing']==0 for r in rows[1:])
# Uniformly bounded physical velocities but a two-field stiffness matrix
# quadratic in physical wavenumber K. In units where neutral sound is one.
# D(K)=[[K, .4K],[.4K,1+K]].  Both branches have derivative 1 at K=0.
def branches(K,s):
    d=m.sqrt(.25+.16*K*K)
    return K+.5+s*d,1+s*.16*K/d
other=[]
for v in (.1,.3,.6,.8):
    lo,hi=0.,3.
    for _ in range(60):
        k=(lo+hi)/2
        y,d=branches(k*k,1)
        if k*d/m.sqrt(y)<v:lo=k
        else:hi=k
    other.append(dict(v=v,k=k,rate=m.sqrt(y)-v*k,reference=m.sqrt(1-v*v)))
print(other)
Path('results.json').write_text(json.dumps(dict(grid=rows,two_fields=other),indent=2)+'\n')
