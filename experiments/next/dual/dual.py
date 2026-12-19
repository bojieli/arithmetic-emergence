"""One identical path, two competing readouts, plus sampling and polarity tests."""
import random,cmath,math,itertools,csv,pathlib,json
from math import pi,tau
root=pathlib.Path(__file__).resolve().parent
def field(z,defects):
    ans=1+0j
    for p in defects:
        if z==p:return 0j
        ans*=(z-p)/abs(z-p)
    return ans
def area(loop):
    return math.fsum((z.imag+w.imag)*(w.real-z.real)/2 for z,w in zip(loop,loop[1:]+loop[:1]))
def wind(loop,defects,n,noise=0,seed=0,sign=1):
    rng=random.Random(seed)
    samples=[];bound=0
    for z,w in zip(loop,loop[1:]+loop[:1]):
        d=w-z
        if not abs(d):continue
        if len(defects):
            r=[abs((z-p)+d*max(0,min(1,((p-z)/d).real))) for p in defects]
            if min(r)<1e-10:return None,False
            bound=max(bound,abs(d)/n*sum(1/x for x in r))
        for i in range(n):
            samples.append(field(z+d*(i/n),defects)**sign*cmath.exp(1j*noise*rng.uniform(-1,1)))
    return round(-math.fsum(cmath.phase(y/x) for x,y in zip(samples,samples[1:]+samples[:1]))/tau),bound+2*noise<pi
def path(a,b):return [0j,1j*b,a+1j*b,a+0j]
def run():
    defects=[x+.5+1j*(y+.5) for x,y in itertools.product(range(-4,4),repeat=2)]
    for a,b in itertools.product(range(-4,5),repeat=2):
        loop=path(a,b)
        w,cert=wind(loop,defects,128)
        assert cert and w==a*b==area(loop)
    out={'aligned':81}
    hist=[]
    for j in range(161):
        a=2+j/80;loop=path(a,4)
        w,c=wind(loop,defects,128)
        if w is not None:assert w==4*math.floor(a+.5)
        hist.append([a,area(loop),w,c])
    with (root/'width.csv').open('w',newline='') as fp:
        x=csv.writer(fp);x.writerow(['width','area','winding','certified']);x.writerows(hist)
    base=path(3,4)
    rng=random.Random(731)
    trials=[]
    for r in range(128):
        loop=[z+complex(rng.uniform(-.3,.3),rng.uniform(-.3,.3)) for z in base]
        for n in [8,128]:
            w,c=wind(loop,defects,n,.15,r)
            trials.append([r,n,area(loop),w,int(c)])
    with (root/'jitter.csv').open('w',newline='') as fp:
        x=csv.writer(fp);x.writerow(['seed','n','area','winding','certified']);x.writerows(trials)
    for n in [8,128]:
        g=[row for row in trials if row[1]==n]
        out[n]=dict(certified=sum(row[4] for row in g),hits=sum(row[3]==12 for row in g),
                    rounded_area_hits=sum(round(row[2])==12 for row in g),min_area=min(row[2] for row in g),
                    max_area=max(row[2] for row in g))
    assert out[128]['hits']==out[128]['certified']==128
    # Singular points, reversed circulation, equal-area translated loop, defect intervention.
    for j in (2.5,3.5):assert wind(path(j,4),defects,128)[0] is None
    less=[p for p in defects if p!=1.5+1.5j]
    out['controls']={}
    for name,loop,ds,sign in [('base',base,defects,1),('reverse',base[::-1],defects,1),
                            ('one_removed',base,less,1),('conjugate',base,defects,-1),
                            ('translation',[z+5 for z in base],defects,1),('no_field',base,[],1)]:
        out['controls'][name]=[area(loop),*wind(loop,ds,128,sign=sign)]
    assert [x[1] for x in out['controls'].values()]==[12,-12,11,-12,0,0]
    (root/'dual.json').write_text(json.dumps(out,indent=2)+'\n')
    print(out)
if __name__=='__main__':run()
