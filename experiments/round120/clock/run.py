"""Prescribed affine-tube clocks with true stride-five counter shifts."""
from math import *
from pathlib import Path
import cmath,subprocess,os,tempfile,json
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
root=Path(__file__).parent
h=.2
K=.20890894205034952
A,B=84.79318771573914,35.209983648649875
def fp(x):return -.8+.2*log(x)
eta=1+.04*fp(A)
G=[2*x/(1+eta) for x in (1,eta,eta,1)]
@lru_cache(None)
def cell(P,r,m):
    # Real symmetric transverse Harper matrix, kx=ky=0. Jacobi rotations.
    k=K/m**2;j=1+K-k
    H=[[0.]*P for _ in range(P)]
    V=[[float(i==l) for l in range(P)] for i in range(P)]
    for i in range(P):
        for s,w in [(1,k),(5,j)]:
            H[i][i]+=w*(4-2*cos(tau*r*s*i/P))
            for a in [-s,s]:H[i][(i+a)%P]-=w
    orig=[row[:] for row in H]
    for _ in range(60):
        change=0.
        for i in range(P):
            for b in range(i+1,P):
                x=H[i][b]
                if abs(x)<1e-16:continue
                change=max(change,abs(x))
                y=(H[b][b]-H[i][i])/(2*x)
                t=copysign(1.,y)/(abs(y)+hypot(1.,y))
                c=1/hypot(1.,t);s=t*c
                H[i][i]-=t*x;H[b][b]+=t*x;H[i][b]=H[b][i]=0
                for l in range(P):
                    if l!=i and l!=b:
                        p,q=H[l][i],H[l][b]
                        H[i][l]=H[l][i]=c*p-s*q
                        H[b][l]=H[l][b]=s*p+c*q
                    p,q=V[l][i],V[l][b]
                    V[l][i],V[l][b]=c*p-s*q,s*p+c*q
        if change<1e-15:break
    index=min(range(P),key=lambda i:H[i][i])
    u=[row[index] for row in V];base=H[index][index]
    err=max(abs(sum(a*b for a,b in zip(row,u))-z*base) for row,z in zip(orig,u))
    assert err<1e-12
    lower=min(sum(a*b for a,b in zip(row,u))/z for row,z in zip(orig,u)) if P==9 else None
    if P==9:
        assert min(u)*max(u)>0 and base-lower<1.e-8
    return dict(P=P,r=r,m=m,base=base,scaled=base*m*m,residual=err,lower=lower,
        gap=sorted(H[i][i] for i in range(P))[1]-base)
def mode(base,q,m):
    K=.20890894205034952/m**2;J=1+.20890894205034952-K
    l=base+4*K*sin(q/2)**2+4*J*sin(2.5*q)**2
    lp=h*(2*K*sin(q)+10*J*sin(5*q))
    lpp=h*h*(2*K*cos(q)+50*J*cos(5*q))
    # derivatives in p, potential divided by gamma, and mixed derivative
    def evolve(x,y):
        j=k=m=n=s=t=w=z=0
        for c,g in zip((A,B,B,A),G):
            d=2+.04*(fp(c)-l);dp=-.04*lp;df=.08*l*g
            w,z=d*w-z+dp*s+df*j+.08*lp*g*x,w
            s,t=d*s-t+df*x,s
            m,n=d*m-n+2*dp*j-.04*lpp*x,m
            j,k=d*j-k+dp*x,j
            x,y=d*x-y,x
        return [x,j,m,s,w],[y,k,n,t,z]
    a,b=evolve(1,0);c,d=evolve(0,1)
    f,fx,fxx,fy,fxy=[(x+y)*.5 for x,y in zip(a,d)]
    if l==0:return sqrt(-fxx/.64)
    angle=acos(f)
    prev=(cmath.exp(-1j*angle)-a[0])/c[0]
    v=-fx/(.8*sin(angle));H=-fy/(.8*sin(angle))
    curv=-(fxx+.64*f*v*v)/(.8*sin(angle))
    Hp=-(fxy+.64*f*v*H)/(.8*sin(angle))
    return prev,v,-curv*H,v*Hp,angle*m/.8,H*m
def speed_bound(P,r,m):
    # Lower bound by row sums on the positive lowest mode, or by the converged eigenvalue minus 1e−8.
    b=cell(P,r,m)['base']-1.e-8
    k=K/m**2;J=1+K-k
    c=mode(0,0,m)
    def Dw(l):
        x=2+.04*(fp(A)-l);y=2+.04*(fp(B)-l)
        a=x*y-2;d=x-y
        return .1*(x+y)*a/sqrt((a*a-d*d)*(4+d*d-a*a))
    n=65536
    delta=pi/n
    best=bound=0
    for j in range(n):
        q=(j+.5)*delta
        l=b+4*k*sin(q/2)**2+4*J*sin(2.5*q)**2
        d=abs(2*k*sin(q)+10*J*sin(5*q))
        best=max(best,h*d*Dw(l)/c)
        bound=max(bound,h*(d+(k+25*J)*delta)*Dw(l-(k+5*J)*delta)/c)
    return dict(r=r,m=m,max_ratio=best,upper=bound)
def setup(P,r,m,speed,grad,gamma=.001):
    b=cell(P,r,m)['base'];c=mode(0,0,m)
    lo,hi=0.,.23 if P==9 else .30/m
    for _ in range(52):
        q=(lo+hi)/2
        if mode(b,q,m)[1]<speed*c:lo=q
        else:hi=q
    if not speed:q=0.
    _,v,a,d,w,H=mode(b,q,m)
    assert abs(v-speed*c)<1e-9,(P,r,m,speed,v,c)
    n=2560*m;dq=tau/n;width=20.
    count=ceil(8*h/(width*dq*m))
    entries=[];M=vel=theory=0.
    for j in range(-count,count+1):
        z=q+j*dq
        u=exp(-.5*(width*j*dq*m/h)**2)
        prev,V,x,y,_,_=mode(b,z,m)
        entries.append((z,u,prev.real,prev.imag))
        W=prev.imag*u*u
        M+=W;vel+=V*W;theory+=(x+y)*W
    scale=.002/sum(e[1] for e in entries)
    entries=[(q0,u*scale,x,y) for q0,u,x,y in entries]
    return dict(P=P,r=r,m=m,b=b,q=q,c=c,speed=speed,v=v,gradient=grad,gamma=gamma,
        n=n,spectral_velocity=vel/M,central_frequency=w,frequency_shift=H,
        phase_rate=w-v*q*m/h,central_acc=a+d,spectral_acc=theory/M,target=c*c-2*v*v),entries
def simulate(job):
    c,entries=job
    g=c['gradient']
    req=' '.join(map(str,[0,c['n'],c['b'],g,c['gamma'],len(entries),c['m']]))+'\n'
    req+=''.join(' '.join(map(str,e))+'\n' for e in entries)
    raw=subprocess.check_output([exe],input=req,text=True)
    rows=[list(map(float,row.split()))[1:] for row in raw.splitlines()]
    assert len(rows)==16
    def accel(k):return (rows[15][k]-2*rows[9][k]+rows[3][k])/48**2
    w=sum((t[0]-60)*t[4] for t in rows)/sum((t[0]-60)**2 for t in rows)
    c.update(acc=accel(2),intensity=accel(3),measured_v=(rows[-1][2]-rows[0][2])/120,
        measured_clock=w,charge=max(abs(u[1]/rows[0][1]-1) for u in rows),
        tube=rows[-1][8],min_amp=rows[-1][5],max_step=rows[-1][6],seam=max(u[7] for u in rows),trace=rows)
    c['tube']=max(c['tube'],sum(abs(u)*hypot(x,y) for q0,u,x,y in entries))
    assert c['tube']<1 and c['max_step']<pi-.05
    return c
groups=[(9,8),(9,16),(5,8)]
jobs={}
for P,m in groups:
    for r in (1,2):
        jobs[P,m,r,None]=setup(P,r,m,0.,0.)
        for g in ([0.,.0001,-.0001,.000001,-.000001,.008,-.008] if P!=5 and m==8 else [0.,.0001,-.0001]):
            jobs[P,m,r,g]=setup(P,r,m,.5 if P==9 else .68,g)
with tempfile.TemporaryDirectory() as d:
    exe=d+'/wave'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',str(root/'wave.cpp'),'-o',exe],check=True)
    with ThreadPoolExecutor(3) as pool:data=dict(zip(jobs,pool.map(simulate,jobs.values())))
results=[]
for (P,m,r,g),plus in data.items():
    if g is None or g<=0:continue
    minus=data[P,m,r,-g]
    rest=data[P,m,r,None]
    vacuum=data[P,m,r,0.]
    def response(name):
        return [(row[name]-vacuum[name])/(sign*.001*g) for row,sign in [(plus,1),(minus,-1)]]
    target=sqrt(1-(vacuum['measured_v']/vacuum['c'])**2)
    record=dict(P=P,m=m,r=r,g=g,speed=vacuum['speed'],velocity=vacuum['measured_v'],c=vacuum['c'],
        target_dilation=target,plane=vacuum['phase_rate']/rest['phase_rate'],
        dilation=vacuum['measured_clock']/rest['measured_clock'],signed=response('acc'),
        odd=sum(response('acc'))/2,intensity=response('intensity'),spectral=vacuum['spectral_acc'],
        target=vacuum['target'],raw_rate_changes=response('measured_clock'))
    # Exploratory calibrated phase response at equal endpoint position.
    a,b=plus['trace'][-1],minus['trace'][-1]
    phase=.5*(a[4]-b[4]+vacuum['q']*m/h*(a[2]-b[2]))
    phi_g=.001*g*vacuum['spectral_velocity']*(.5*120**2-24**2*(.25-1/pi**2))
    record.update(phase_response=phase,phase_ratio=phase/(phi_g*vacuum['frequency_shift']),
        rate_vacuum=vacuum['measured_clock'],rate_rest=rest['measured_clock'])
    if g<=.0001:assert abs(record['odd']-record['spectral'])<.005
    results.append(record)
    print(P,m,r,g,*[round(record[k],7) for k in ('target_dilation','plane','dilation','odd','spectral','target')],record['signed'],flush=True)
bounds=[speed_bound(P,r,m) for P,m in groups if P==9 for r in (1,2)]
print('bounds',bounds,'tube',max(o['tube'] for o in data.values()))
out=dict(bounds=bounds,cells=[cell(P,r,m) for P in set(p for p,m in groups) for r in (1,2) for m in (4,8,16,32,64)],summary=results,records=list(data.values()))
(root/'results.json').write_text(json.dumps(out,indent=1)+'\n')
