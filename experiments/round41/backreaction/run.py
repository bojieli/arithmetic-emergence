"""Probe matched hidden excitations. Secant solver from round 40."""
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
def trace(rule,law,sep,offset,eps,amp):
    G=graphs[law]
    x={idx(1,1,z,2):amp for z in range(5) if amp}
    if eps:
        x[idx(0,0,offset,0)]=eps
        x[idx(0,0,(offset+sep)%5,0)]=-eps
    z={}
    values=[];h=[];means=[]
    for n in range(5):
        values.append(fsum(x.get(idx(1,1,k,0),0.) for k in range(5))/5)
        h.append(energy(x,z,G))
        base={}
        for i,a in x.items():
            X,Y,Z,W=sites[i]
            key=X,Y,W
            base[key]=base.get(key,0.)+a/5
        means.append(base)
        rhs={i:-v for i,v in z.items()}
        for i,v in x.items():
            rhs[i]=rhs.get(i,0.)+1.72*v
            for j in G[i]:rhs[j]=rhs.get(j,0.)+.04*v
            if rule=='explicit' and v:rhs[i]+=.008*v*log(abs(v))
        z,x=x,({i:root(v,z.get(i,0.)) for i,v in rhs.items()} if rule=='dg' else rhs)
    return values,h,means

def case(rule,law,eps,A,offset=0):
    n=2 if rule=='dg' else 3
    va,ea,ma=trace(rule,law,1,offset,eps,A)
    vb,eb,mb=trace(rule,law,2,offset,eps,A)
    gap=[v-u for u,v in zip(va,vb)]
    earlier=[max(abs(u.get(k,0)-v.get(k,0)) for k in u.keys()|v.keys()) for u,v in zip(ma,mb)]
    u1,e1,_=trace(rule,law,1,offset,eps,0)
    u2,e2,_=trace(rule,law,2,offset,eps,0)
    v0,e0,_=trace(rule,law,1,offset,0,A)
    mixed=[va[n]-u1[n]-v0[n],vb[n]-u2[n]-v0[n]]
    assert abs(e1[0]-e2[0])<1e-14 and abs(ea[0]-eb[0])<1e-14 and abs(ea[0]-e1[0]-e0[0])<1e-14
    assert max(earlier[:n])<1e-15 and max(abs(u1[n]),abs(u2[n]))<1e-15
    assert abs(gap[n]-mixed[1]+mixed[0])<1e-16
    if rule=='dg':
        assert max(abs(v-a[0]) for a in [ea,eb,e1,e2,e0] for v in a)<1e-12
    if rule=='linear' or law=='flat':assert max(earlier)<1e-15
    if law!='flat' and rule!='linear':
        assert abs(mixed[1]-2*mixed[0])<1e-16 and gap[n]>0.
    return dict(rule=rule,law=law,eps=eps,probe=A,offset=offset,n=n,
                target_A=va,target_B=vb,visible_Linf=earlier,hidden_energy=e1[0],
                energy_A=ea,energy_B=eb,hidden_only_A=u1,hidden_only_B=u2,probe_only=v0,
                mixed=mixed,contrast=gap[n],relative=gap[n]/v0[n],normalized=gap[n]*A/eps**2)
if __name__=='__main__':
    rows=[case(r,l,.025,.25,o) for r in ('explicit','dg','linear') for l in ('product','flat','reverse') for o in range(5)]
    sweep=[case(r,'product',a*f,a) for r in ('explicit','dg') for a in (.1,.25,.5) for f in (.4,.2,.1,.05,.025,.0125)]
    for v in rows:
        if v['offset']==0:print(v['rule'],v['law'],v['mixed'],v['relative'],v['normalized'])
    for v in rows+sweep:
        if v['rule']=='explicit' and v['law']!='flat':
            F=lambda x:x*log(x)
            A=v['probe'];e=v['eps']
            pred=.008*.04**2/5*(F(A+e)+F(A-e)-2*F(A))
            assert abs(v['contrast']-pred)<1.e-16
    for v in rows:
        assert abs(v['contrast']-next(u for u in rows if u['rule']==v['rule'] and u['law']==v['law'])['contrast'])<1e-16
    Path(__file__).with_name('results.json').write_text(json.dumps(dict(controls=rows,sweep=sweep),indent=2)+'\n')
