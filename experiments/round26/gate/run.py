"""Python 3.9+ standard library. Independent response and full-field solvers."""
import json
from pathlib import Path
from math import log,pi,tau,sin,sqrt
from cmath import exp
from itertools import product
alpha=.1
omega=sqrt(1.3)
names=(1,4,2)
def order(i): return sum(n for k,n in enumerate(names) if i&(1<<k))
pairs=(3,5,6) # bit masks for the three pairings

def jets(T,steps,p=48,block=(),direct=True):
    # Each row is w,z,w',z'. Coefficients of the positive phase sector.
    lam=[(2*p/12*sin(pi*order(i)/p))**2 for i in range(8)]
    y=[(int(i in (1,2,4)),0,0,0) for i in range(8)]
    partitions=[[(j,i-j) for j in range(1,i) if (j&i)==j] for i in range(8)]
    def force(y):
        result=[]
        for i,(w,z,d,e) in enumerate(y):
            if i in block:
                result.append((0,0,0,0))
                continue
            fw=fz=w+z
            for j,k in partitions[i]:
                a,b=y[j][:2]
                c,f=y[k][:2]
                q=.5*(a*c-b*f)
                fw+=q+a*f
                fz+=-q+b*c
                if direct:
                    for l,m in partitions[k]:
                        g,h=y[l][:2]
                        s,t=y[m][:2]
                        fw+=-a*g*s/6+b*h*t/3-a*h*t/2
                        fz+=-b*h*t/6+a*g*s/3-b*g*s/2
            result.append((d,e,-2j*omega*d-lam[i]*w+alpha*fw,
                                2j*omega*e-lam[i]*z+alpha*fz))
        return result
    def advance(y,k,h): return [tuple(a+h*b for a,b in zip(u,v)) for u,v in zip(y,k)]
    h=T/steps
    for _ in range(steps):
        a=force(y)
        b=force(advance(y,a,h/2))
        c=force(advance(y,b,h/2))
        d=force(advance(y,c,h))
        for k in (a,b,c,d):
            y=advance(y,k,h/(6 if k is a or k is d else 3))
    return y[7][0]

def mechanism(T,p=48,steps=160):
    allpaths=jets(T,steps,p)
    direct=jets(T,steps,p,pairs)
    indirect=jets(T,steps,p,(),False)
    via=[allpaths-jets(T,steps,p,(i,)) for i in pairs]
    assert abs(allpaths-direct-indirect)<1e-13 and abs(sum(via)-indirect)<1e-13
    assert abs(jets(T,steps,p,pairs,False))<1e-25
    return dict(T=T,p=p,steps=steps,full=abs(allpaths),direct=abs(direct),
                via_pair_magnitudes=list(map(abs,via)),via5_complex=[via[0].real,via[0].imag],
                relative_change=abs(via[0]/allpaths),indirect=abs(indirect),
                early_direct_ratio=abs(direct)/(.05*T*T),
                early_via5_ratio=abs(via[0])/(omega*alpha**2*T**5/30))

def full(A=.08,K=4,p=48,steps=32,block=(),seed=1):
    # Fourier readout after Verlet integration in the original frame.
    def wave(r): return [exp(1j*tau*j*r/p) for j in range(p)]
    def coef(u,f): return sum(a*b.conjugate() for a,b in zip(u,f))/p
    U,V,W=map(wave,names)
    target=wave(sum(names))
    removed=[wave(s*order(i)) for i in block for s in (1,-1)]
    def force(u):
        acc=[(a+b-2*c)*(p/12)**2-(1.3-alpha*log(max(abs(c)**2,1e-200)))*c
             for a,b,c in zip(u[-1:]+u[:-1],u[1:]+u[:1],u)]
        for f in removed:
            v=coef(acc,f)
            acc=[a-v*b for a,b in zip(acc,f)]
        return acc
    dt=1/steps
    total=0j
    phases=[exp(1j*tau*k/K) for k in range(K)]
    for a,b,c in product(phases,repeat=3):
        u=[seed+A*(a*x+b*y+c*z) for x,y,z in zip(U,V,W)]
        prev=[(1-1j*omega*dt)*x+.5*dt**2*y for x,y in zip(u,force(u))]
        for _ in range(steps):
            prev,u=u,[2*x-y+dt**2*z for x,y,z in zip(u,prev,force(u))]
        total+=coef(u,target)*(a*b*c).conjugate()
    obs=total*exp(-1j*omega)/(K*A)**3
    predicted=jets(1,160,p,block)
    return dict(A=A,K=K,steps=steps,p=p,seed=seed,block=[order(i) for i in block],
                measured=abs(obs),raw=abs(obs)*A**3,weak_limit=abs(predicted) if seed else None,
                complex_relative_error=abs(obs/predicted-1) if seed else None)
def graph(A=.1,K=4,p=48,steps=48,block=(),asym=0,link=1,T=1):
    # K_{2,2}, unequal first link in the broken symmetry control
    def wave(r): return [exp(1j*tau*j*r/p) for j in range(p)]
    def coef(u,f): return sum(a*b.conjugate() for a,b in zip(u,f))/p
    U,V,W=map(wave,names)
    target=wave(sum(names))
    removed=[wave(s*order(i)) for i in block for s in (1,-1)]
    def force(u):
        out=[]
        for j,x in enumerate(u):
            l,m=(2,3) if j<2 else (0,1)
            g=link+(asym if j%2==0 else 0)
            acc=[(a+b-2*c)*(p/12)**2-(1.3-alpha*log(max(abs(c)**2,1e-200)))*c+g*(d-c)+link*(e-c)
                 for a,b,c,d,e in zip(x[-1:]+x[:-1],x[1:]+x[:1],x,u[l],u[m])]
            for f in removed:
                v=coef(acc,f)
                acc=[a-v*b for a,b in zip(acc,f)]
            out.append(acc)
        return out
    dt=T/steps
    total=0j
    phases=[exp(1j*tau*k/K) for k in range(K)]
    for a,b,c in product(phases,repeat=3):
        u=[[1+A*(s*(a*x+b*y)+t*c*z) for x,y,z in zip(U,V,W)] for s,t in [(1,0),(-1,0),(0,1),(0,-1)]]
        prev=[[(1-1j*omega*dt)*x+.5*dt**2*y for x,y in zip(row,ff)] for row,ff in zip(u,force(u))]
        for _ in range(steps):
            prev,u=u,[[2*x-y+dt**2*z for x,y,z in zip(row,old,ff)] for row,old,ff in zip(u,prev,force(u))]
        total+=(coef(u[2],target)-coef(u[3],target))*(a*b*c).conjugate()/2
    obs=total*exp(-1j*omega*T)/(K*A)**3
    return dict(T=T,A=A,K=K,steps=steps,p=p,block=[order(i) for i in block],asym=asym,link=link,measured=abs(obs),raw=abs(obs)*A**3)
def reduced_graph(T,steps,p=48):
    # Rotating frame, nonzero sectors only. Variables (w,z,dw,dz).
    labels=(1,4,2,5,5,7)
    gaps=[2+(2*p/12*sin(pi*i/p))**2 for i in labels]
    y=[(1,0,0,0)]*3+[(0,0,0,0)]*3
    def force(y):
        acc=[]
        for i,(w,z,d,e) in enumerate(y):
            h=k=alpha*(w+z)
            if i in (3,4):
                h+=2*y[7-i][0]
                k+=2*y[7-i][1]
            if i in (3,5):
                a,b=y[0 if i==3 else 2][:2]
                c,f=y[1 if i==3 else 4][:2]
                h+=alpha*(a*c+a*f+b*c-b*f)
                k+=alpha*(b*f+b*c+a*f-a*c)
            acc.append((d,e,-2j*omega*d-gaps[i]*w+h,2j*omega*e-gaps[i]*z+k))
        return acc
    def add(y,x,s):
        return [tuple(a+b*s for a,b in zip(i,j)) for i,j in zip(y,x)]
    dt=T/steps
    for _ in range(steps):
        a=force(y)
        b=force(add(y,a,dt/2))
        c=force(add(y,b,dt/2))
        d=force(add(y,c,dt))
        for k,h in zip((a,b,c,d),(1,2,2,1)):
            y=add(y,k,h*dt/6)
    q=y[5][0]
    return dict(T=T,p=p,steps=steps,amplitude=abs(q),short_time_ratio=abs(q/(-1j*omega*alpha**2*T**7/315)))
reduced=[reduced_graph(t,160) for t in (.025,.05,.1,.5,1,2,4,8)]
reduced.extend([reduced_graph(1,320),reduced_graph(1,160,192),reduced_graph(1,160,768)])
print(reduced,flush=True)
graphrows=[]
for A,K,s,asym,link in [(.15,4,32,0,1),(.075,4,64,0,1),(.0375,4,128,0,1),(.075,4,64,.3,1),(.075,4,64,0,0),(.075,5,64,0,1)]:
    for b in [(),(3,)]:
        g=graph(A,K,48,s,b,asym,link)
        graphrows.append(g)
        print(g,flush=True)
for b in [(),(3,)]:
    graphrows.append(graph(.075,4,48,256,b,T=8))
    print(graphrows[-1],flush=True)
records=[mechanism(T) for T in (.05,.1,.2,.5,1,2,4,8)]
records.extend([mechanism(1,48,320),mechanism(1,192),mechanism(1,768)])
for r in records: print(r,flush=True)
checks=[full(A,K,48,s,b) for b in [(),(3,),pairs] for A,K,s in [(.15,4,32),(.075,4,64),(.0375,4,128),(.0375,5,128)]]
checks.append(full(seed=0))
for row in checks: print(row)
assert abs(reduced[0]["short_time_ratio"]-1)<.01
assert abs(graphrows[4]["measured"]/reduced[4]["amplitude"]-1)<.01
assert graphrows[3]["measured"]/graphrows[2]["measured"]<2e-5
assert graphrows[7]["measured"]>graphrows[6]["measured"]
assert max(c["complex_relative_error"] for c in checks[:-1] if c["steps"]==128)<.0005
Path(__file__).with_name("results.json").write_text(json.dumps(dict(response=records,simulation=checks,graph=graphrows,reduced_graph=reduced),indent=2)+'\n')
