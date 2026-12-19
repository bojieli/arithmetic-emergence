from math import sqrt,exp,erf,pi,log,inf,fsum
import json
from pathlib import Path

def law(g,shifts):
    points=[(0.,0.)]+sorted((float(a)**2,g*float(a)**2*scale) for a,scale in shifts.items())
    potential=0.;table=[]
    for (lo,F),(hi,G) in zip(points,points[1:]):
        a=(G-F)/(hi-lo)
        b=F-lo*a
        c=potential-lo*(.5*lo*a+b)
        table.append((lo,hi,a,b,c))
        potential+=(F+G)*.5*(hi-lo)
    return table

def gaussian(z,m):
    if z==inf:return m**-1.5
    w=sqrt(m*z)
    return (erf(w)-2/sqrt(pi)*w*exp(-m*z))/m**1.5

def moments(I,table):
    if I>table[-1][1]:raise ValueError('above 160')
    mu=P=0.
    for lo,hi,a,b,c in table:
        if I<=lo:break
        l=log(I/hi) if I>hi else 0.
        u=log(I/lo) if lo else inf
        A=a*I*(gaussian(u,2)-gaussian(l,2))
        B=b*(gaussian(u,1)-gaussian(l,1))
        R=c/I*4/(3*sqrt(pi))*(u**1.5-l**1.5) if lo else 0.
        mu+=A+B;P+=.5*A-R
    return mu,P

def slope(z):
    t=[1.6*(j-.5*(len(z)-1)) for j in range(len(z))]
    return fsum(x*y for x,y in zip(t,z))/fsum(x*x for x in t)

def predict(c,g,table,mode,sub=2):
    s=c['width'];N=s**3*c['amp']**2
    D,E=c['curvature']
    y=[s,s,0.,0.,0.];dt=1.6/sub
    def rate(y):
        x,z,a,b,theta=y
        if min(x,z)<.02:raise ValueError('collapse')
        I=N/(x*x*z)
        if mode=='plane':mu,P=moments(I,table)
        elif mode=='free':mu=P=0.
        else:mu=g*I/2**1.5;P=.5*mu
        return [a,b,D*D/x**3+2*D*P/x,E*E/z**3+2*E*P/z,D/x**2+.5*E/z**2+mu+1.5*P]
    def advance(k,weight):
        return [v+weight*dt*w for v,w in zip(y,k)]
    theta=[0.];peak=c['amp']
    for n in range(c['steps']//8):
        for _ in range(sub):
            try:
                a=rate(y);b=rate(advance(a,.5));e=rate(advance(b,.5));f=rate(advance(e,1.))
                y=advance([i+2*j+2*k+l for i,j,k,l in zip(a,b,e,f)],1/6)
                if min(y[0],y[1])<=0.:raise ValueError('collapse')
                peak=max(peak,sqrt(N/(y[0]**2*y[1])))
            except ValueError as err:
                return dict(mode=mode,failed=str(err),up_to=n*1.6)
        theta.append(y[-1])
    return dict(mode=mode,failed=None,rad=y[0]/s,ax=y[1]/s,peak=peak,phase=slope(theta))

def build(sub):
    src=json.loads(Path('inputs.json').read_text())
    g=src['g'];table=law(g,src['shifts'])
    out=[]
    for x in src['cases']:
        if x['c']['r']>=0 or not x['c']['q']:continue
        models=[predict(x['c'],g,table,key,sub) for key in ('free','cubic','plane')]
        out.append(dict(n=x['n'],i=x['i'],a=x['c']['amp'],s=x['c']['width'],pred=models))
    return out

if __name__=='__main__':
    a=build(2);b=build(4)
    differences=[]
    for x,y in zip(a,b):
        for u,v in zip(x['pred'],y['pred']):
            if u['failed'] or v['failed']:continue
            differences.append(max(abs(u[k]-v[k]) for k in ('rad','ax','phase')))
        if x['n']==90:print(y)
    print('maximum step effect',max(differences))
    Path('predictions.json').write_text(json.dumps(b,indent=1)+'\n')
