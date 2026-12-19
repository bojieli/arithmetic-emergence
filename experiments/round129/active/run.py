from math import sin,cos,sqrt,acos,pi,log,tau
from pathlib import Path
import json,subprocess,tempfile,cmath,functools
root=Path(__file__).resolve().parent
K=.20890894205034952
C=12*(1+K)
dt=.2
f=[.2*log(x)-.8 for x in (84.79318771573914,35.209983648649875,35.209983648649875,84.79318771573914)]
g=2/(2+.04*f[0])
e=[g,2-g,2-g,g]
Z=4/sum(1/(e[i]*e[i-1]) for i in range(4))
E2=sum(a*a for a in e)/4
E3=sum(a**3 for a in e)/4
c2=(1+K)*E2/Z
gamma=.001
@functools.lru_cache(None)
def profile(p,r,n):
    if not r:return [1],0.
    k=K/n**2
    B=1+K-k
    m=5 if p==5 or r%5==0 else 25
    def L(x):
        return [sum(w*((4-2*cos(tau*i*r*d/p))*x[i]-x[(i-d)%m]-x[(i+d)%m]) for w,d in ((k,1),(B,5))) for i in range(m)]
    x=[1]*m
    for _ in range(600):
        a=[(8*k if m==5 else 12)*u-v for u,v in zip(x,L(x))]
        x=[u/max(a) for u in a]
    l=sum(a*b for a,b in zip(x,L(x)))/sum(t*t for t in x)
    assert max(abs(a-l*b) for a,b in zip(L(x),x))<1e-10
    return x,l
def matrix(l,j,density):
    a,b,c,d=1.,0.,0.,1.
    p,q,r,s=0.,0.,0.,0.
    x,y,z,w=0.,0.,0.,0.
    for h,u in zip(e,f):
        t=2+.04*(u-l)
        k=.08*gamma*density*j*j*h
        p,q,r,s=t*p-r+k*a,t*q-s+k*b,p,q
        x,y,z,w=t*x-z-.04*a,t*y-w-.04*b,x,y
        a,b,c,d=t*a-c,t*b-d,a,b
    theta=acos((a+d)/2)
    return theta,(cmath.exp(-1j*theta)-a)/b,(p+s)/(2*theta*sin(theta)),-(x+w)/(2*sin(theta))
def wave(p,r,n,q,top=False):
    x,u=profile(p,r,n)
    k=q*.2/n
    a=K/n**2;b=1+K-a
    l=u+4*a*sin(k/2)**2+4*b*sin(5*k/2)**2
    deriv=.2/n*(2*a*sin(k)+10*b*sin(5*k))
    if top:
        l=C-l;deriv=-deriv
    j=1 if r else 1-l/C
    def average(d):
        m=len(x)
        out=0
        for i,v in enumerate(x):
            val=(6-2*cos(tau*r*d*i/p)-2*cos(k*d))*v-x[(i+d)%m]-x[(i-d)%m]
            out+=v*val
        return out/sum(t*t for t in x)
    d1=average(1)
    d4=average(4)
    if top:d1=12-d1
    density=a*(.8*d1+.2*d4)
    theta,prev,sens,dl=matrix(l,j,density)
    v=1.;w=prev
    integral=0
    for h,t in zip(e,f):
        integral+=h*abs(v)**2/4
        w,v=v,(2+.04*(t-l))*v-w
    velocity=dl*deriv*n/.8
    omega=theta*n/.8
    energy=omega*prev.imag*n/(2*dt)
    source=gamma*j*j*density*n*n*integral/2
    ratio=source/energy
    assert abs(ratio-sens)<1e-10
    return dict(p=p,r=r,n=n,q=q,k=k,top=top,lam=l,interaction=density,full=ratio*l/density,omega=omega,velocity=velocity,ratio=ratio,
          sensitivity=sens,energy=energy,source=source,prev=[prev.real,prev.imag],
          momentum_ratio=ratio*omega*velocity/(q*c2) if q and not top else None)
def calc():
    rows=[]
    for n in (1,2,4,8,16,32,64,128):
        for p,r in ((5,1),(5,2),(25,1),(25,5),(5,0)):
            for q in (0.,.25,-.25,.5,1.,2.):
                if r or q:rows.append(wave(p,r,n,q))
    high=[wave(5,r,1,q,top) for r in (0,1,2) for top in (False,True) for q in (0.,.1,1.,2.,3.,5.,10.,15.) if r or q]
    def fits(cases):
        lo=min(t['ratio'] for t in cases);hi=max(t['ratio'] for t in cases)
        return dict(low=lo,high=hi,best=2*lo*hi/(lo+hi),worst=(hi-lo)/(hi+lo))
    fits0={str(n):fits([r for r in rows if r['n']==n]) for n in (1,2,4,8,16,32,64,128)}
    fits1={str(n):fits([r for r in rows if r['n']==n and r['r']]) for n in (1,2,4,8,16,32,64,128)}
    z=dict(charged_low=fits1,Z=Z,E2=E2,E3=E3,c2=c2,limit=gamma*E3/E2,acceleration_limit=gamma*E3/E2/Z,rows=rows,
        high=high,combined=fits(high),charged=fits([v for v in high if v['r']]),fits=fits0)
    (root/'modes.json').write_text(json.dumps(z,indent=2)+'\n')
    print(Z,E2,E3,c2,z['limit'],z['charged'],z['combined'],fits0)
if __name__=='__main__':calc()
def check():
    cases=[]
    for n in (1,2,8):
        for p,r in ((5,1),(5,2),(25,1),(25,5),(5,0)):
            for sign in ((-1,1,0) if r else (-1,1)):
                for amp in (.001,.01):cases.append((p,r,n,sign,0,amp))
    for r in (0,1,2):
        for amp in (.001,.01,.05):cases.append((5,r,1,1,1,amp))
    rows=[];models=[]
    for i,(p,r,n,s,top,amp) in enumerate(cases):
        x,_=profile(p,r,n)
        t=wave(p,r,n,s*pi/4,top)
        X=(1+top)*p
        rows.append([i,p,r,n,40*n if s else 1,s,top,4,amp,*t['prev'],*[x[j%len(x)] for j in range(X)]])
        models.append(t)
    with tempfile.TemporaryDirectory() as d:
        exe=d+'/sim'
        subprocess.run(['c++','-std=c++17','-O3',str(root/'check.cpp'),'-o',exe],check=True)
        data=''.join(' '.join(map(str,row))+'\n' for row in rows)
        out=subprocess.check_output([exe],input=data,text=True)
    (root/'raw.txt').write_text(out)
    values=[]
    for line in out.splitlines():
        i,charge,direct,restore,net,peak=map(float,line.split())
        i=int(i);p,r,n,s,top,amp=cases[i];t=models[i]
        energy=charge*n**3*t['omega']
        assert peak<1 and energy>0
        obs=direct*n**3/energy
        values.append(dict(case=cases[i],peak=peak,energy=energy,ratio=obs,net_ratio=net*n**3/energy,
           relerr=obs/t['ratio']-1,identity=(net-direct+restore)/direct,pred=t['ratio']))
    (root/'checks.json').write_text(json.dumps(values,indent=2)+'\n')
    for amp in (.001,.01,.05):
        for top in (0,1):
            subset=[t for t in values if t['case'][-1]==amp and t['case'][-2]==top]
            if subset:print(amp,top,len(subset),max(abs(t['relerr']) for t in subset),max(abs(t['identity']) for t in subset))
if __name__=='__main__':check()
