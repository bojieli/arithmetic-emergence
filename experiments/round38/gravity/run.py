"""Differential response on the 10 x 10 x 5 arithmetic graph times a 9-cycle."""
import itertools,math as m,json
from pathlib import Path
from collections import deque
dt=.2
h2=.04
pts=list(itertools.product(range(10),range(10),range(5),range(9)))
ids={p:i for i,p in enumerate(pts)}
def links(x,y,z,w):
    return [ids[i%10,j%10,k%5,l%9] for i,j,k,l in
        [(x+1,y,z,w),(x-1,y,z,w),(x,y+1,z+x,w),(x,y-1,z-x,w),(x,y,z,w+1),(x,y,z,w-1)]]
G=[links(*p) for p in pts]
N=len(G)
assert all(len(set(row))==6 and all(i in G[j] for j in row) for i,row in enumerate(G))
dist=[-1]*N;dist[0]=0;count=[0]*N;count[0]=1
q=deque([0])
while q:
    i=q.popleft()
    for j in G[i]:
        if dist[j]<0:
            dist[j]=dist[i]+1;q.append(j)
        if dist[j]==dist[i]+1:count[j]+=count[i]
diam=max(dist)
def evolution(u,p):
    return [2*x-y+h2*(sum(u[j] for j in row)-7*x+(.1*x*m.log(x*x) if x else 0.)) for row,x,y in zip(G,u,p)]
def mass(u):
    return [.8-.1*m.log(x*x) for x in u]
def probe(v,b,mu,weights=None):
    if weights is None:
        return [2*x-y+h2*(sum(v[j] for j in row)-(6+r)*x) for row,x,y,r in zip(G,v,b,mu)]
    return [2*x-y+h2*(sum(w*(v[j]-x) for j,w in zip(row,ws))-r*x) for row,x,y,r,ws in zip(G,v,b,mu,weights)]
def relative(x,y):
    return m.sqrt(sum((a-b)**2 for a,b in zip(x,y))/sum(a*a for a in x))
def trial(name,u):
    p=u[:]
    v=[1.]+[0.]*(N-1);b=[0.]*N
    c=v[:];d=b[:]
    fd={eps:[([x+sign*eps*j for x,j in zip(u,v)],p) for sign in (1,-1)] for eps in (1e-4,1e-5,1e-6)}
    front=[]
    hist=[]
    stays=[0.]*N
    walk=[1]+[0]*(N-1)
    after=[]
    for t in range(2*diam+1):
        mu=mass(u)
        # Positive control: change link weights symmetrically with intensity.
        L=[.2*x*x/(1+x*x) for x in u]
        W=[[1-(L[i]+L[j])/2 for j in row] for i,row in enumerate(G)]
        if t<=diam:
            shell=[i for i,r in enumerate(dist) if r==t]
            ratios=[v[i]/(h2**t*count[i]) for i in shell]
            controls=[c[i]/(h2**t*count[i]) for i in shell]
            assert all(v[i]==c[i]==0 for i,r in enumerate(dist) if r>t)
            front.append(dict(t=t,n=len(shell),err=max(abs(z-1) for z in ratios),
                              weighted_min=min(controls),weighted_max=max(controls)))
        if t>0 and t<=diam+1:
            s=[i for i,r in enumerate(dist) if r==t-1]
            residual=[abs(v[i]/h2**(t-1)-h2*walk[i]-stays[i])/count[i] for i in s]
            after.append(dict(t=t,max_error=max(residual),mean_stay_sum=sum(stays[i]/count[i] for i in s)/len(s)))
        if t<=diam:
            for i,r in enumerate(dist):
                if r==t:
                    stays[i]=sum(stays[j] for j in G[i] if dist[j]==t-1)+count[i]*(2-h2*(6+mu[i]))
            walk=[sum(walk[j] for j in row) for row in G]
        errors={}
        for eps,pair in fd.items():
            a,z=pair
            dv=[(x-y)/(2*eps) for x,y in zip(a[0],z[0])]
            errors[str(eps)]=relative(v,dv)
            fd[eps]=[(evolution(x,y),x) for x,y in pair]
        hist.append(dict(t=t,center=u[0],minimum_abs=min(map(abs,u)),center_mass2=mu[0],
                         response=v[0],weighted_response=c[0],fd_relative=errors))
        if t==2*diam: final=v[:]  # Preserve the state of the last recorded tick.
        u,p=evolution(u,p),u
        v,b=probe(v,b,mu),v
        c,d=probe(c,d,mu,W),c
    return dict(name=name,front=front,after=after,hist=hist,final=final,following=v)
def local_dispersion(A):
    # Recover frozen spectrum from a nonlinear one-step perturbation of a uniform state.
    u=[A]*N
    eps=1e-5
    rows=[]
    for k in range(5):
        z=2*m.pi*k/9
        mode=[m.cos(w*z) for x,y,j,w in pts]
        tests=[evolution([A+s*eps*t for t in mode],u) for s in (1,-1)]
        r=[(x-y)/(2*eps) for x,y in zip(*tests)]
        lam=(2-sum(x*y for x,y in zip(r,mode))/sum(x*x for x in mode))/h2
        freq=2*m.asin(dt*m.sqrt(lam)/2)/dt
        speed=m.sin(z)/(m.sqrt(lam)*m.sqrt(1-h2*lam/4))
        rows.append(dict(k=k,lattice_k2=4*m.sin(z/2)**2,measured=lam,frozen_omega=freq,frozen_group_speed=speed))
    intercept=rows[0]['measured']
    slope=(rows[1]['measured']-intercept)/rows[1]['lattice_k2']
    return dict(A=A,intercept=intercept,slope=slope,heldout_max=max(abs(q['measured']-intercept-slope*q['lattice_k2']) for q in rows[2:]),modes=rows)
if __name__=='__main__':
    bgs=[('low',[.5]*N),('high',[2.]*N),('lump',[.5+1.5*m.exp(-d*d/6) for d in dist])]
    tr=[trial(*x) for x in bgs]
    diff=[relative(tr[0]['final'],x['final']) for x in tr]
    following=[relative(tr[0]['following'],x['following']) for x in tr]
    for row in tr:
        assert row['hist'][-1]['response']==row['final'][0]
        del row['final'],row['following']
        print(row['name'],diam,max(x['err'] for x in row['front']),row['front'][-1],min(t['minimum_abs'] for t in row['hist']),row['hist'][-1])
    spec=[local_dispersion(A) for A in (.5,1,2)]
    for row in tr:
        assert max(t['err'] for t in row['front'])<1e-14
        assert max(t['max_error'] for t in row['after'])<1e-12
        assert max(t['fd_relative']['1e-05'] for t in row['hist'])<1e-7
        assert row['front'][-1]['weighted_max']<.8
    for q in spec:
        assert abs(q['slope']-1)<2e-9 and q['heldout_max']<5e-9
    print(diff)
    Path(__file__).with_name('results.json').write_text(json.dumps(dict(N=N,diameter=diam,tests=tr,final_tick=2*diam,final_relative=diff,following_tick=2*diam+1,following_relative=following,frozen=spec),indent=2)+'\n')
