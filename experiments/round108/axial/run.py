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
def mode(base,q):
    l=base+4*K*sin(q/2)**2+4*sin(2.5*q)**2
    lp=h*(2*K*sin(q)+10*sin(5*q))
    lpp=h*h*(2*K*cos(q)+50*cos(5*q))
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
    angle=acos(f)
    prev=(cmath.exp(-1j*angle)-a[0])/c[0]
    v=-fx/(.8*sin(angle));H=-fy/(.8*sin(angle))
    curv=-(fxx+.64*f*v*v)/(.8*sin(angle))
    Hp=-(fxy+.64*f*v*H)/(.8*sin(angle))
    return prev,v,-curv*H,v*Hp
def setup(r,b,v,width=20.,grad=.0001,gamma=.001,ramp=40.,N=4096):
    base=cell(r)
    lo,hi=(0,.18) if b=='L' else (.2,.65)
    for _ in range(52):
        q=(lo+hi)/2
        if (mode(base,q)[1]<v)==(b=='L'):lo=q
        else:hi=q
    prev,speed,a,d=mode(base,q)
    # Gaussian amplitude proportional to exp(-width^2 dp^2/2)
    dq=tau/N
    bins=ceil(8*h/(width*dq))
    entries=[];M=vel=force=rate=0
    for j in range(-bins,bins+1):
        z=q+j*dq
        amplitude=exp(-.5*(width*j*dq/h)**2)
        p,u,y,e=mode(base,z)
        entries.append((z,amplitude,p.real,p.imag))
        W=p.imag*amplitude**2
        M+=W;vel+=u*W;force+=y*W;rate+=e*W
    return dict(r=r,branch=b,v=v,q=q,width=width,grad=grad,gamma=gamma,ramp=ramp,n=N,base=base,
                center=a+d,spectral_speed=vel/M,force_term=force/M,rate_term=rate/M,expected=(force+rate)/M*gamma/.001),entries
def run(pair):
    c,entries=pair
    g=c['grad']
    data=''
    for i,k in enumerate([0.,g,-g]):
        data+=' '.join(map(str,[i,c['n'],c['base'],k,c['gamma'],c['ramp'],len(entries)]))+'\n'
        data+=''.join(' '.join(map(str,e))+'\n' for e in entries)
    lines=subprocess.check_output([exe],input=data,text=True).splitlines()
    tr=[[],[],[]]
    for row in lines:
        key,*vals=row.split()
        tr[int(key)].append(list(map(float,vals)))
    assert all(len(x)==26 for x in tr)
    def predict(t):
        R=c['ramp'];a=min(t,R)
        I=.5*(a-R/pi*sin(pi*a/R))+max(0,t-R)
        J=.25*a*a-.5*(a*R/pi*sin(pi*a/R)+(R/pi)**2*(cos(pi*a/R)-1))+.5*max(0,t*t-R*R)
        return (c['force_term']*(t*I-J)+c['rate_term']*J)*c['gamma']*g
    def delta(x):
        return (x[25]-2*x[15]+x[5])/80**2
    for j,name in [(2,'symplectic'),(3,'intensity')]:
        ys=[[z[j] for z in u] for u in tr]
        odd=[(u-v)*.5 for u,v in zip(ys[1],ys[2])]
        c[name]=dict(coeff=delta(odd)/(.001*g),plus=(delta(ys[1])-delta(ys[0]))/(.001*g),
            minus=(delta(ys[0])-delta(ys[2]))/(.001*g),vacuum=delta(ys[0])/(.001*g),
            final=odd[-1],max_error=max(abs(x-predict(t*8)) for t,x in enumerate(odd)))
    c.update(charge_error=max(abs(v[1]/u[0][1]-1) for u in tr for v in u),seam=max(v[5] for u in tr for v in u),
        measured_speed=(tr[0][-1][2]-tr[0][0][2])/200,expected_displacement=predict(200),trace=tr)
    print(c['r'],c['branch'],c['v'],c['width'],c['grad'],c['gamma'],*(round(k,8) for k in [c['center'],c['expected'],c['symplectic']['coeff'],c['intensity']['coeff'],c['expected_displacement'],c['symplectic']['final']]),c['seam'],flush=True)
    return c
tasks=[setup(r,b,v) for r in (1,2) for b in 'LH' for v in (.5,.68)]
for r in (1,2):
    tasks.extend([setup(r,'L',.68,width=36.),setup(r,'L',.68,grad=.00005),setup(r,'L',.68,gamma=0.)])
# Exploratory after the protocol cases. Locate both plane-wave and finite-width transitions.
transitions=[]
for r in (1,2):
    roots={}
    for key in ('center','expected'):
        lo=.5;hi=.68
        for i in range(22):
            mid=(lo+hi)/2
            if setup(r,'L',mid)[0][key]>0: lo=mid
            else: hi=mid
        roots[key]=(lo+hi)/2
    transitions.append(roots)
    for dv in (-.002,0,.002):
        tasks.append(setup(r,'L',roots['expected']+dv))
with tempfile.TemporaryDirectory() as d:
    exe=d+'/wave'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',str(root/'wave.cpp'),'-o',exe],check=True)
    with ThreadPoolExecutor(3) as pool:out=list(pool.map(run,tasks))
assert all(abs(row['symplectic']['coeff']-row['expected'])<.005 for row in out)
assert all(row['charge_error']<1e-11 and row['seam']<1e-17 for row in out)
assert all(row['symplectic']['coeff']*row['expected']>0 for row in out[:8])
for r,roots in enumerate(transitions):
    below,mid,above=out[14+r*3:17+r*3]
    for key in ('symplectic','intensity'):
        y=below[key]['coeff'];z=above[key]['coeff']
        assert y>0>z
        roots[key]=below['v']+.004*y/(y-z)
    print(roots)
(root/'transitions.json').write_text(json.dumps(transitions,indent=1)+'\n')
(root/'results.json').write_text(json.dumps(out,indent=1)+'\n')
