"""Full periodic link evolution and a separately implemented line model. Python 3.9+."""
import json,math,random
from itertools import product
from pathlib import Path
if not __debug__:raise RuntimeError("enable assertions")
nx,ny,nw=48,6,2
dx=.5
N=[1-.25/math.cosh((i-nx/2)*dx/6)**2 for i in range(nx)]
M=[(N[i]+N[(i+1)%nx])/2 for i in range(nx)]
def dot(u,v):return math.fsum(x*y for x,y in zip(u,v))
def error(u,v):return max(abs(x-y) for x,y in zip(u,v))
def axpy(x,y,t):return [a+t*b for a,b in zip(x,y)]
def combine(*terms):
    row={}
    for s,p in terms:
        for j,t in p.items():row[j]=row.get(j,0)+s*t
    return {j:t for j,t in row.items() if t}
def line_force(a,y,shift=False):
    # Direct centered five-point stencil, with all variables at X sites.
    g=[M[i]*(a[(i+1)%nx]-a[i]) for i in range(nx)]
    t=[N[i-int(shift)]*(a[i-1]-2*a[i]+a[(i+1)%nx]) for i in range(nx)]
    return [(g[i-1]-g[i]+(t[i-1]-2*t[i]+t[(i+1)%nx] if y else 0))/dx**2 for i in range(nx)]

def construct(p):
    assert nx%p==ny%p==0
    sites=list(product(range(nx),range(ny),range(nw),range(p)))
    n=len(sites)
    idx={s:i for i,s in enumerate(sites)}
    X,Y,W,Z=([] for _ in range(4))
    for x,y,w,z in sites:
        X.append(idx[(x+1)%nx,y,w,z])
        Y.append(idx[x,(y+1)%ny,w,(z+x)%p])
        W.append(idx[x,y,(w+1)%nw,z])
        Z.append(idx[x,y,w,(z+1)%p])
    assert all(Y[X[i]]==X[Y[Z[i]]] for i in range(n))
    shifts=(X,Y,W)
    def div(v):
        r=[0.]*n
        for j,T in enumerate(shifts):
            for i,k in enumerate(T):
                r[k]+=v[j*n+i];r[i]-=v[j*n+i]
        return r
    def grad(f):return [f[k]-f[i] for T in shifts for i,k in enumerate(T)]
    h=[{i:1,Y[Z[i]]:-1,n+X[i]:1,n+Z[i]:-1} for i in range(n)]
    rows=[]
    # Geometry is represented by sparse edge incidences. H rows are pooled by Z orbit.
    def append(row,weight):
        rows.append((weight/dx**2,tuple(row.items())))
    for i,(x,y,w,z) in enumerate(sites):
        for j,T in enumerate((X,Y)):
            append({2*n+T[i]:1,2*n+i:-1,j*n+W[i]:-1,j*n+i:1},M[x] if j==0 else N[x])
        for j,T in enumerate(shifts):
            append(combine((1,h[T[i]]),(-1,h[i]),(1,{j*n+i:1,j*n+Z[i]:-1})),
                   N[(x+1)%nx] if j==0 else N[x])
        if z==0:
            append(combine(*[(1,h[i+k]) for k in range(p)]),M[x]/p)
    def adj(values):
        out=[0.]*(3*n)
        for v,(_,row) in zip(values,rows):
            for i,k in row:out[i]+=v*k
        return out
    def stiffness(a):
        return adj(weight*sum(a[i]*k for i,k in row) for weight,row in rows)
    rates=[N[x] for x,y,w,z in sites]*3
    def lift(u,v):return [0.]*n+[u[x] for x,y,w,z in sites]+[v[x] for x,y,w,z in sites]
    def take(a):return [a[j*n+idx[x,0,0,0]] for j in (1,2) for x in range(nx)]
    rng=random.Random(917+p)
    a=[rng.uniform(-1,1) for _ in rates]
    e=adj(rng.uniform(-.1,.1) for _ in rows)
    f=[rng.randrange(-9,10) for _ in sites]
    gauge=grad(f)
    # Test the unweighted measuring rows themselves, with integers.
    assert all(sum(gauge[i]*k for i,k in row)==0 for _,row in rows)
    assert max(abs(x) for x in div(e))<1e-12
    return rates,stiffness,div,lift,take,a,e,len(rows)

def run(p,short=False):
    rates,L,div,lift,take,a,e,count=construct(p)
    def evolve(a,e,dt,steps,neutral=None):
        def rate(v):return [n*x for n,x in zip(rates,v)]
        velocity_div=peak_gauss=peak_mod=peak_raw=peak_error=0.
        profiles=[]
        f=L(a)
        for t in range(steps+1):
            if neutral:
                u,v,r,s=neutral
                fy,fw=line_force(u,True),line_force(v,False)
                peak_error=max(peak_error,error(a,lift(u,v)),error(e,lift(r,s)),error(f,lift(fy,fw)))
                profiles.extend(take(a)+take(e))
            H=.5*(dot(e,rate(e))+dot(a,f))
            discrete=H-dt**2/8*dot(f,rate(f))
            if t==0:raw0,mod0=H,discrete
            peak_mod=max(peak_mod,abs(discrete/mod0-1))
            peak_raw=max(peak_raw,abs(H/raw0-1))
            peak_gauss=max(peak_gauss,max(abs(x) for x in div(e)))
            velocity_div=max(velocity_div,max(abs(x) for x in div(rate(e))))
            if t==steps:break
            # Velocity Verlet. Stiffness at the next step supplies the final half kick.
            e=axpy(e,f,-dt/2)
            a=axpy(a,rate(e),dt)
            f=L(a)
            e=axpy(e,f,-dt/2)
            if neutral:
                r=axpy(r,fy,-dt/2);s=axpy(s,fw,-dt/2)
                u=[x+dt*n*b for x,n,b in zip(u,N,r)]
                v=[x+dt*n*b for x,n,b in zip(v,N,s)]
                r=axpy(r,line_force(u,True),-dt/2);s=axpy(s,line_force(v,False),-dt/2)
                neutral=(u,v,r,s)
        assert peak_mod<1e-11 and peak_gauss<1e-11 and peak_error<1e-10
        return dict(dt=dt,steps=steps,max_gauss=peak_gauss,max_velocity_divergence=velocity_div,modified_energy_relative_drift=peak_mod,
                    physical_energy_relative_drift=peak_raw,neutral_max_error=peak_error if neutral else None),profiles
    coarse,_=evolve(a,e,dx/12,2 if short else 12)
    fine,_=evolve(a,e,dx/24,4 if short else 24)
    assert fine["physical_energy_relative_drift"]<.35*coarse["physical_energy_relative_drift"]
    assert coarse['max_velocity_divergence']>1e-5
    u=[math.exp(-((i-nx/3)*dx)**2/1.8) for i in range(nx)]
    v=[.8*math.exp(-((i-round(29*nx/48))*dx)**2/2.4) for i in range(nx)]
    r=[.13*math.sin(2*math.pi*i/nx) for i in range(nx)]
    s=[.17*math.cos(4*math.pi*i/nx) for i in range(nx)]
    mismatch=error(line_force(u,True),line_force(u,True,True))
    assert mismatch>1e-4
    neutral,profiles=evolve(lift(u,v),lift(r,s),dx/12,3 if short else 24,(u,v,r,s))
    return dict(period=p,vertices=len(rates)//3,links=len(rates),stored_rows=count,gradient_annihilation_exact=True,
                full_coarse=coarse,full_fine=fine,neutral=neutral,misplaced_KX_error=mismatch),profiles
if __name__=='__main__':
    a,x=run(2);b,y=run(3)
    assert error(x,y)<1e-11
    result=dict(base=[nx,ny,nw],dx=dx,computations=[a,b],max_neutral_difference_between_periods=error(x,y))
    result["large_periods"]=[]
    for nx,ny,nw,p in ((10,15,10,5),(9,9,9,9),(11,11,11,11),(12,12,12,6),(12,12,12,12)):
        N=[1-.25/math.cosh((i-nx/2)*dx/6)**2 for i in range(nx)]
        M=[(N[i]+N[(i+1)%nx])/2 for i in range(nx)]
        rec,z=run(p,True)
        rec["base"]=[nx,ny,nw]
        result["large_periods"].append(rec)
        if p==6:reference=z
        if p==12:
            result["same_base_6_vs_12"]=error(reference,z)
            assert result["same_base_6_vs_12"]<1e-11
    print(result)
    Path(__file__).with_name('results.json').write_text(json.dumps(result,indent=2)+'\n')
