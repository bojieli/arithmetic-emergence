"""First-contact readout using actual local secant trajectories and independent scalar predictions."""
import itertools,math,json,random
from pathlib import Path
from functools import lru_cache
from math import log,log1p,fsum
sites=list(itertools.product(range(10),range(10),range(5),range(9)))
def idx(x,y,z,w):return ((x%10*10+y%10)*5+z%5)*9+w%9
def graph(law):
    def adj(x,y,z,w):
        t={'product':x,'flat':0,'reverse':-x,'parity':x%2}[law]
        return [idx(x+1,y,z,w),idx(x-1,y,z,w),idx(x,y+1,z+t,w),idx(x,y-1,z-t,w),idx(x,y,z,w+1),idx(x,y,z,w-1)]
    return [adj(*i) for i in sites]
graphs={key:graph(key) for key in ['product','flat','reverse','parity']}
def potential(x):return .05*x*x*(1-2*log(abs(x))) if x else 0.
def launch(x):return (25*x*x+potential(x))/2
def energy(x,z,G):
    return .5*fsum(25*(x.get(i,0)-z.get(i,0))**2+x.get(i,0)*(7*z.get(i,0)-sum(z.get(j,0) for j in G[i]))+potential(x.get(i,0))+potential(z.get(i,0)) for i in x.keys()|z.keys())
def divided(y,z):
    if y==-z:return 0.
    if y==z:return -.2*y*log(abs(y))
    m,n=sorted((abs(y),abs(z)))
    r=m/n
    t=(r-1)*(r+1)
    f=1. if not r else 0. if t==0 else 1-r*r*(log1p(t) if r>.5 else 2*log(r))/t
    return .05*(y+z)*(f-2*log(n))
@lru_cache(None)
def root(b,z):
    y=b
    assert abs(b)<96 and abs(z)<100
    for _ in range(48):
        v=b-.04*divided(y,z)
        if abs(v-y)<=1.e-15*(abs(b)+abs(y)+abs(z)):return v
        y=v
    raise ValueError('local iteration failed')
def simulate(a,b,w,levels,rule='dg',law='product'):
    T=max(a,b)+w
    G=graphs[law]
    x={};z={};target=0.;drift=0.;exchanges=[]
    vals=[]
    for t in range(T+2):
        drives=[]
        if t==T-b-w:drives.append((idx(a,0,0,-w),1.))
        if t==T-a-w:drives.extend((idx(0,b,j,w),v) for j,v in enumerate(levels) if v)
        for i,v in drives:
            x[i]=x.get(i,0.)+v
            target+=launch(v)
        if rule!='linear':
            E=energy(x,z,G)
            if drives:exchanges.append([t,E])
            drift=max(drift,abs(E-target))
        if t>=T:vals.append(fsum(x.get(idx(a,b,j,0),0.) for j in range(5)))
        if t>T:break
        rhs={i:-v for i,v in z.items()}
        for i,v in x.items():
            rhs[i]=rhs.get(i,0.)+1.72*v
            for j in G[i]:rhs[j]=rhs.get(j,0.)+.04*v
            if rule=='explicit' and v:rhs[i]+=.008*v*log(abs(v))
        z,x=x,({i:root(v,z.get(i,0.)) for i,v in rhs.items()} if rule=='dg' else rhs)
    return vals,drift,target,exchanges
# Independent forward prediction with interval halving.
@lru_cache(None)
def F(s):
    if s==0:return 0.
    assert 0<s<1
    lo,hi=0.,s
    for _ in range(60):
        y=(lo+hi)/2
        if y*(1+.002*(1-2*log(y)))<s:lo=y
        else:hi=y
    return (lo+hi)/2
@lru_cache(None)
def front(n,w,x):
    if n+w==0:return x
    return F(incoming(n,w,x))
def incoming(n,w,x):
    assert n+w>0
    return .04*((front(n-1,w,x) if n else 0.)+(front(n,w-1,x) if w else 0.))
def score(a,b,w,rule,law):
    y=[];drift=0.
    for j in range(5):
        vals,err,energy,stages=simulate(a,b,w,[float(k==j) for k in range(5)],rule,law)
        y.append(vals);drift=max(drift,err)
    X,Y=zip(*y)
    pick=lambda v:max(range(5),key=v.__getitem__) if max(v)-min(v)>1.e-14 else None
    actual=({'product':a,'flat':0,'reverse':-a,'parity':a%2}[law]*b)%5
    data=dict(a=a,b=b,w=w,first=X,second=Y,pick=pick(X),late=pick(Y),contrast=max(X)-min(X),late_contrast=max(Y)-min(Y))
    if rule=='dg':
        A,B=incoming(b,w,1.),incoming(a,w,1.)
        gap=F(A+B)-F(A)-F(B)
        assert abs(gap-data['contrast'])<1.e-14 and pick(X)==actual
        assert drift<1.e-11 and energy<40
        data.update(energy=energy,drift=drift,stages=stages,error=abs(gap-data['contrast']))
    if rule=='explicit':
        assert pick(X)==None and pick(Y)==actual
        data.update(energy=energy,drift=drift,stages=stages)
    if rule=='linear':assert pick(X)==pick(Y)==None
    return data
def one(a,b,w,levels):
    (val,late),err,energy,stages=simulate(a,b,w,levels)
    A=incoming(b,w,1.)
    Bs=[incoming(a,w,r) for r in levels]
    z=[fsum(F(t+(A if i==j else 0.)) for j,t in enumerate(Bs)) for i in range(5)]
    pick=min(range(5),key=lambda j:abs(z[j]-val)) if max(z)-min(z)>1.e-14 else None
    assert err<1.e-11 and energy<40 and abs(z[a*b%5]-val)<1.e-14
    assert pick==(None if levels[0]==levels[-1] else a*b%5)
    return dict(a=a,b=b,w=w,levels=levels,first=val,predictions=z,pick=pick,energy=energy,drift=err,stages=stages,gap=min(b-a for a,b in zip(z,z[1:])))
def main():
    tests=[]
    for rule,law,allw in [('dg','product',False),('dg','product',True),('explicit','product',False),('linear','product',False),('dg','reverse',False),('dg','flat',False),('dg','parity',False)]:
        rows=[score(a,b,int(allw or a==0 or b==0),rule,law) for a in range(5) for b in range(5)]
        r=dict(law=law,rule=rule,allw=allw,first_hits=sum(i['pick']==i['a']*i['b']%5 for i in rows),
               late_hits=sum(i['late']==i['a']*i['b']%5 for i in rows),min_contrast=min(i['contrast'] for i in rows),min_late=min(i['late_contrast'] for i in rows))
        if rule=='dg':r.update(drift=max(i['drift'] for i in rows),error=max(i['error'] for i in rows))
        if rule=='explicit': r.update(drift=max(i['drift'] for i in rows))
        print(r,flush=True)
        tests.append(dict(**r,rows=rows))
    coded=[one(a,b,int(a==0 or b==0),levels) for levels in [[.1,.3,.5,.7,.9],[.4]*5] for a in range(5) for b in range(5)]
    print('coded',min(i['gap'] for i in coded[:25]),max(i['drift'] for i in coded),max(i['energy'] for i in coded))
    noise=[]
    rng=random.Random(2059)
    for sd in (1.e-10,1.e-9,1.e-8,1.e-7,1.e-6):
        hit=[0,0,0,0]
        for p,row in enumerate(coded[:25]):
            for _ in range(1000):
                obs=row['first']+rng.gauss(0,sd)
                hit[0]+=min(range(5),key=lambda i:abs(row['predictions'][i]-obs))==row['pick']
                for j,(case,key) in enumerate([(0,'first'),(2,'second'),(0,'second')],1):
                    values=tests[case]['rows'][p][key]
                    hit[j]+=max(range(5),key=lambda i:values[i]+rng.gauss(0,sd))==row['pick']
        noise.append(dict(sd=sd,hits=hit))
    print(noise)
    (Path(__file__).resolve().parent/'results.json').write_text(json.dumps(dict(tests=tests,coded=coded,noise=noise),indent=1)+'\n')
if __name__=='__main__':main()
