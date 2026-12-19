"""Independent Floquet packet, parity tangent wave, and finite-width ray prediction."""
from math import *
from pathlib import Path
import cmath,subprocess,os,tempfile,json
from concurrent.futures import ThreadPoolExecutor
root=Path(__file__).parent
h=.2
K=.20890894205034952
A,B=84.79318771573914,35.209983648649875
def fp(x):return -.8+.2*log(x)
eta=1+.04*fp(A)
G=[2*x/(1+eta) for x in (1,eta,eta,1)]
def cell(r):
    u=[1.]*5
    for _ in range(500):
        y=[u[j-1]+u[(j+1)%5]+(4+2*cos(tau*r*j/5))*u[j] for j in range(5)]
        u=[z/y[0] for z in y]
    return K*(8-y[0])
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
    return prev,v,-curv*H,v*Hp
def setup(r,m,width=20.,grad=.0001,gamma=.001,ramp=24.,law=0):
    base=cell(r)/m**2
    N=(2560 if width==20 else 4096)*m
    c=mode(0,0,m)
    v=.68*c
    lo,hi=0.,.18/m
    for _ in range(52):
        q=(lo+hi)/2
        if mode(base,q,m)[1]<v:lo=q
        else:hi=q
    prev,speed,a,d=mode(base,q,m)
    assert abs(speed-v)<1.e-8
    dq=tau/N
    bins=ceil(8*h/(m*width*dq))
    entries=[];M=vel=force=rate=limit=0
    for j in range(-bins,bins+1):
        z=q+j*dq
        amplitude=exp(-.5*(width*j*dq*m/h)**2)
        p,u,y,e=mode(base,z,m)
        entries.append((z,amplitude,p.real,p.imag))
        W=p.imag*amplitude**2
        M+=W;vel+=u*W;force+=y*W;rate+=e*W
        limit+=(c*c-2*u*u)*W
    return dict(r=r,m=m,law=law,c=c,v=v,q=q,width=width,grad=grad,gamma=gamma,ramp=ramp,n=N,base=base,
                center=a+d,spectral_speed=vel/M,force_term=force/M,rate_term=rate/M,expected=(force+rate)/M*gamma/.001,
                target=c*c-2*v*v,target_packet=limit/M),entries
def run(pair):
    c,entries=pair
    g=c['grad']
    data=''
    for i,k in enumerate([0.,g,-g]):
        data+=' '.join(map(str,[i,c['n'],c['base'],k,c['gamma'],c['ramp'],len(entries),c['m'],c['law']]))+'\n'
        data+=''.join(' '.join(map(str,e))+'\n' for e in entries)
    lines=subprocess.check_output([exe],input=data,text=True).splitlines()
    tr=[[],[],[]]
    for row in lines:
        key,*vals=row.split()
        tr[int(key)].append(list(map(float,vals)))
    assert all(len(x)==16 for x in tr)
    def predict(t):
        R=c['ramp'];a=min(t,R)
        I=.5*(a-R/pi*sin(pi*a/R))+max(0,t-R)
        J=.25*a*a-.5*(a*R/pi*sin(pi*a/R)+(R/pi)**2*(cos(pi*a/R)-1))+.5*max(0,t*t-R*R)
        return (c['force_term']*(t*I-J)+c['rate_term']*J)*c['gamma']*g
    def delta(x):
        return (x[15]-2*x[9]+x[3])/48**2
    for j,name in [(2,'symplectic'),(3,'intensity')]:
        ys=[[z[j] for z in u] for u in tr]
        odd=[(u-v)*.5 for u,v in zip(ys[1],ys[2])]
        c[name]=dict(coeff=delta(odd)/(.001*g),plus=(delta(ys[1])-delta(ys[0]))/(.001*g),
            minus=(delta(ys[0])-delta(ys[2]))/(.001*g),vacuum=delta(ys[0])/(.001*g),
            final=odd[-1],max_error=max(abs(x-predict(t*8)) for t,x in enumerate(odd)))
    c.update(charge_error=max(abs(v[1]/u[0][1]-1) for u in tr for v in u),seam=max(v[5] for u in tr for v in u),
        measured_speed=(tr[0][-1][2]-tr[0][0][2])/120,expected_displacement=predict(120),trace=tr)
    c['physical_gradient']=g/c['m']
    c['raw_odd_acceleration']=.001*g*c['symplectic']['coeff']
    c['microscopic_gradient']=g/c['m']**2
    c['microscopic_odd_acceleration']=c['raw_odd_acceleration']/c['m']
    c['coefficient_per_physical_gradient']=c['symplectic']['coeff']*c['m']
    print(c['r'],c['m'],c['law'],c['width'],g,c['gamma'],*(round(k,8) for k in [c['c'],c['target'],c['center'],c['expected'],c['symplectic']['coeff'],c['symplectic']['plus'],c['symplectic']['minus'],c['intensity']['coeff']]),c['seam'],flush=True)
    return c
tasks=[setup(r,m) for m in (1,2,4,8) for r in (1,2)]
tasks+=[setup(1,8,grad=g) for g in (1.e-6,1.e-5,.00025,.001,.004,.008)]
tasks+=[setup(1,m,gamma=0.) for m in (2,8)]
tasks+=[setup(1,8,grad=.008,law=2),setup(1,8,grad=.008,law=1)]
with tempfile.TemporaryDirectory() as d:
    exe=d+'/wave'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',str(root/'wave.cpp'),'-o',exe],check=True)
    with ThreadPoolExecutor(3) as pool:out=list(pool.map(run,tasks))
assert all(t['symplectic']['coeff']<0 for t in out[:2])
assert all(t['symplectic']['coeff']>0 for t in out[2:8])
assert all(abs(t['symplectic']['coeff']-t['target'])<.005 for t in out[6:8])
assert all(abs(t['measured_speed']-t['spectral_speed'])<1e-9 for t in out)
assert all(t['charge_error']<1e-10 and t['seam']<1e-12 for t in out)
assert all(abs(row['symplectic'][side]-row['expected'])<.005 for row in out[:8] for side in ('plus','minus'))
# Exploratory instrument floor. Independent errors at three times for each of vacuum and positive gradient.
noise=[]
for sigma in (1.e-10,1.e-9,1.e-8,1.e-7):
    choices=[]
    for i in (8,9,6,10,11,12,13):
        row=out[i]
        bias=row['symplectic']['plus']-row['expected']
        sd=sqrt(12)*sigma/(48**2*.001*row['grad'])
        choices.append(dict(g=row['grad'],bias=bias,sd=sd,rmse=hypot(bias,sd)))
    noise.append(dict(sigma=sigma,choices=choices,best=min(choices,key=lambda z:z['rmse'])))
(root/'precision.json').write_text(json.dumps(noise,indent=1)+'\n')
(root/'results.json').write_text(json.dumps(out,indent=1)+'\n')
