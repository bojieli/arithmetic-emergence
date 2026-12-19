"""Arithmetic graph with quartic bonds. Python standard library."""
from pathlib import Path
import math as M,itertools,json,cmath
from collections import deque
dt=.2
P=list(itertools.product(range(10),range(10),range(5),range(9)))
index={p:i for i,p in enumerate(P)}
N=len(P)
G=[[] for _ in P]
edges=[]
for i,(x,y,z,w) in enumerate(P):
    for p in (((x+1)%10,y,z,w),(x,(y+1)%10,(z+x)%5,w),(x,y,z,(w+1)%9)):
        j=index[p]
        edges.append((i,j))
        G[i].append(j)
        G[j].append(i)
assert all(len(set(g))==6 for g in G)
dist=[-1]*N
dist[0]=0
q=deque([0])
paths=[0]*N
paths[0]=1
while q:
    i=q.popleft()
    for j in G[i]:
        if dist[j]<0:
            q.append(j)
            dist[j]=dist[i]+1
        if dist[j]==dist[i]+1:
            paths[j]+=paths[i]
D=max(dist)
def mass(a):
    return .8-.1*M.log(a*a)
def sq(x):
    return sum(abs(a)**2 for a in x)
def difference(x,y):
    return M.sqrt(sq(a-b for a,b in zip(x,y))/sq(x))
def force(x,L):
    out=[a*(.1*M.log(a*a)-1) if a else 0 for a in x]
    for i,j in edges:
        a,b=x[i],x[j]
        d=a-b
        k=1+.5*L*(a*a+b*b)
        out[i]-=k*d+.5*L*a*d*d
        out[j]+=k*d-.5*L*b*d*d
    return out
def tangent(x,y,L,frozen=False):
    out=[-mass(a)*v for a,v in zip(x,y)]
    for i,j in edges:
        a,b=x[i],x[j]
        d=a-b
        k=1+.5*L*(a*a+b*b)
        if not frozen:
            k+=L*d*d
            out[i]-=L*(2*a*d-.5*d*d)*y[i]
            out[j]-=L*(-2*b*d-.5*d*d)*y[j]
        z=k*(y[i]-y[j])
        out[i]-=z
        out[j]+=z
    return out
def advance(x,p,f):
    return [2*a-b+dt*dt*c for a,b,c in zip(x,p,f)]
def front(x,L):
    p=x[:]
    y=[1.]+[0.]*(N-1)
    b=[0.]*N
    vf,vp=y,b
    pert={eps:[([u+s*eps*v for u,v in zip(x,y)],p) for s in (1,-1)] for eps in (1e-4,1e-5,1e-6)}
    predicted=[1.]+[0.]*(N-1)
    rows=[]
    for t in range(D+1):
        shell=[i for i,d in enumerate(dist) if d==t]
        ratios=[y[i]/(paths[i]*dt**(2*t)) for i in shell]
        err=max(abs(y[i]/(predicted[i]*dt**(2*t))-1) for i in shell)
        outside=max((abs(y[i]) for i,d in enumerate(dist) if d>t),default=0)
        fd={str(eps):difference(y,[(a-b)/(2*eps) for a,b in zip(pair[0][0],pair[1][0])]) for eps,pair in pert.items()}
        rows.append(dict(t=t,lo=min(ratios),hi=max(ratios),outside=outside,front_error=err,
                         frozen_relative=difference(y,vf),min_abs=min(map(abs,x)),fd=fd))
        if t==D: break
        for i in shell:
            for j in G[i]:
                if dist[j]==t+1:
                    k=1+L*(.5*(x[i]**2+x[j]**2)+(x[i]-x[j])**2)
                    predicted[j]+=predicted[i]*k
        vf,vp=advance(vf,vp,tangent(x,vf,L,True)),vf
        y,b=advance(y,b,tangent(x,y,L)),y
        for eps,pair in pert.items():
            pert[eps]=[(advance(a,z,force(a,L)),a) for a,z in pair]
        x,p=advance(x,p,force(x,L)),x
    return rows
def dispersion(A,L):
    rows=[]
    x=[A]*N
    for direction,period in ((3,9),(0,10),(1,10)):
        for r in range(period//2+1):
            k=M.tau*r/period
            v=[M.cos(k*p[direction]) for p in P]
            eps=1e-5
            fp,fm=[force([a+sign*eps*b for a,b in zip(x,v)],L) for sign in (1,-1)]
            val=sum((m-p)*z for p,m,z in zip(fp,fm,v))/(2*eps*sq(v))
            lattice=4*M.sin(k/2)**2
            rows.append(dict(axis=direction,r=r,k2=lattice,response=val,
                omega=2*M.asin(dt*M.sqrt(val)/2)/dt))
    base=rows[0]['response']
    slope=(rows[1]['response']-base)/rows[1]['k2']
    return dict(A=A,L=L,base=base,slope=slope,speed=M.sqrt(slope),
                heldout=max(abs(row['response']-base-slope*row['k2']) for row in rows[2:]),rows=rows)
def leakage(x,L):
    out=[]
    for k in range(3):
        ph=[cmath.exp(1j*M.tau*k*z/5) for z in range(5)]
        v=[ph[z] for _,_,z,_ in P]
        a=tangent(x,v,L)
        coeff={}
        for (x0,y,z,w),val in zip(P,a):
            key=(x0,y,w)
            coeff[key]=coeff.get(key,0)+val*ph[z].conjugate()/5
        projected=[coeff[x0,y,w]*ph[z] for x0,y,z,w in P]
        out.append(dict(label=k,off_sector_fraction=difference(a,projected)**2))
    return out
def potential(a):
    return .5*(1.1-.1*M.log(a*a))*a*a if a else 0.
def energy(x,v,L):
    return .5*sq(v)+sum(map(potential,x))+sum(.5*(1+.5*L*(x[i]**2+x[j]**2))*(x[i]-x[j])**2 for i,j in edges)
def discrete_grad(x,y,L):
    def secant(a,b):
        if a==b: return a*(1-.1*M.log(a*a)) if a else 0.
        if not a or abs(b-a)>.1*abs(a):
            return (potential(b)-potential(a))/(b-a)
        t=(b-a)/a
        return .5*((a+b)*(1.1-.1*M.log(a*a))-.2*a*(1+t)**2*M.log1p(t)/t)
    grad=[secant(a,b) for a,b in zip(x,y)]
    for i,j in edges:
        a,b,c,d=x[i],x[j],y[i],y[j]
        avg=.5*((a-b)+(c-d))
        K=1+.25*L*(a*a+b*b+c*c+d*d)
        f=.125*L*((a-b)**2+(c-d)**2)
        grad[i]+=K*avg+f*(a+c)
        grad[j]-=K*avg-f*(b+d)
    return grad
def test_energy(x,L,h,implicit=False):
    v=[0.]*N
    E=energy(x,v,L)
    errors=[]
    iters=[]
    f=force(x,L)
    for _ in range(round(3.2/h)):
        q=[a+h*b+.5*h*h*c for a,b,c in zip(x,v,f)]
        if implicit:
            for it in range(80):
                g=discrete_grad(x,q,L)
                new=[a+h*b-.5*h*h*c for a,b,c in zip(x,v,g)]
                delta=max(abs(a-b) for a,b in zip(q,new))
                q=new
                if delta<5e-13: break
            assert delta<5e-13
            iters.append(it+1)
            v=[b-h*c for b,c in zip(v,g)]
            f=force(q,L)
        else:
            nxt=force(q,L)
            v=[a+.5*h*(b+c) for a,b,c in zip(v,f,nxt)]
            f=nxt
        x=q
        errors.append(abs(energy(x,v,L)/E-1))
    return dict(h=h,implicit=implicit,initial=E,iterations=iters,peak=max(errors),end=errors[-1])
if __name__=='__main__':
    L=.2
    lump=[.5+1.5*M.exp(-d*d/6) for d in dist]
    front_data={str(l):front(lump,l) for l in (0.,L)}
    spec=[dispersion(A,l) for l in (0.,L) for A in (.5,1,2)]
    leak={name:leakage(x,L) for name,x in [('central_invariant',[1+.5*M.cos(M.tau*w/9) for _,_,_,w in P]),('central_modulated',[1+.5*M.cos(M.tau*z/5) for _,_,z,_ in P]),('lump',lump)]}
    leak['central_modulated_original']=leakage([1+.5*M.cos(M.tau*z/5) for _,_,z,_ in P],0)
    # Linearized implicit step. Given displacement zero and initial velocity
    # delta_0, solve (I+h^2 H/4) q = h delta_0 at background A=1.
    a=[1.]*N
    pulse=[dt]+[0.]*(N-1)
    resp=pulse[:]
    for _ in range(40):
        resp=[u+.25*dt**2*v for u,v in zip(pulse,tangent(a,resp,L))]
    implicit_tail=[max(abs(resp[i]) for i,d in enumerate(dist) if d==j) for j in range(D+1)]
    en=[test_energy(lump,L,h) for h in (.2,.1,.05)]+[test_energy(lump,L,.2,True)]
    for row in front_data.values(): print(row[-1])
    print([(r['A'],r['slope'],r['heldout']) for r in spec])
    print(leak,en)
    assert min(implicit_tail)>0
    assert max(abs(row['slope']-1-row['L']*row['A']**2) for row in spec)<1e-9
    assert max(row['heldout'] for row in spec)<1e-8
    for history in front_data.values():
        assert max(row['outside'] for row in history)==0
        assert max(row['front_error'] for row in history)<1e-12
        assert max(row['fd']['1e-05'] for row in history)<1e-7
    assert en[-1]['peak']<1e-9 and en[2]['peak']<en[1]['peak']<en[0]['peak']
    result=dict(implicit_tail=implicit_tail,N=N,diameter=D,front=front_data,dispersion=spec,leakage=leak,energy=en)
    Path(__file__).with_name('results.json').write_text(json.dumps(result,indent=2)+'\n')
