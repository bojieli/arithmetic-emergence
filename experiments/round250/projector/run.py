"""Finite-epsilon traveling coefficients and axisymmetric stationary envelope."""
from math import *
import json,tempfile,subprocess,os
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
root=Path(__file__).parent
k0=.20890894205034952
A,B=84.79318771573914,35.209983648649875
f=[-.8+.2*log(u) for u in (A,B,B,A)]
eta=1+.04*f[0]
e=[2*x/(1+eta) for x in (1,eta,eta,1)]
E2=sum(x*x for x in e)/4
E6=sum(x**6 for x in e)/4
Z=4/sum(1/e[i]/e[i-1] for i in range(4))
@lru_cache(None)
def trans(r):
    def val(q):
        u=[1.]*5
        for _ in range(200):
            y=[u[i-1]+u[(i+1)%5]+(4+2*cos(2*pi*r*i/5+q))*u[i] for i in range(5)]
            u=[v/y[0] for v in y]
        return 8-y[0]
    a=val(0)
    return a,(16*(val(.002)-a)-(val(.004)-a))/(12*.002**2)
def coeff(r,eps,speed,frac):
    k=k0*eps**2;j=1+k0-k
    b,z=trans(r)
    stiff=E2*(j+.04*k)
    c=sqrt(stiff/Z);v=speed*c;boost=1/sqrt(1-speed*speed)
    h=.2*eps
    def mode(q,phi=0):
        lam=k*b+4*k*sin(.5*q)**2+4*j*sin(2.5*q)**2
        density=k*(b+4*(.8*sin(.5*q)**2+.2*sin(2*q)**2))
        x,y=2+.04*(f[0]-lam+.002*density*phi*e[0]),2+.04*(f[1]-lam+.002*density*phi*e[1])
        t=x*y-2;d=x-y
        D=.5*(t*t-d*d)-1
        sinth=sqrt((1-D)*(1+D))
        slope=.04*(x+y)*t/(4*h*sinth)
        slope2=(-.04**2*(2*t+(x+y)**2)/(4*h)-D*4*h*slope*slope)/sinth
        l1=h*(2*k*sin(q)+10*j*sin(5*q))
        l2=h*h*(2*k*cos(q)+50*j*cos(5*q))
        F=.00008*density*(t*(e[0]*y+e[1]*x)-d*(e[0]-e[1]))
        alpha=F/(4*h*sinth)
        return acos(D)/(4*h),slope*l1,.5*(slope*l2+slope2*l1*l1),slope*eps**2*(j+.04*k*z),alpha
    lo=0.;hi=.30*eps if speed>.68 else .18*eps
    for _ in range(52):
        q=(lo+hi)/2
        if mode(q)[1]<v:lo=q
        else:hi=q
    if v==0:q=0
    w,u,Dw,Dp,alpha=mode(q)
    assert abs(u-v)<1e-8 and min(Dw,Dp)>0
    hq=.003*h
    def curvature(d):return (mode(q+d)[0]+mode(q-d)[0]-2*w)/(2*(d/h)**2)
    finite_Dw=(4*curvature(hq)-curvature(2*hq))/3
    check=(mode(q,-.01)[0]-mode(q,.01)[0])/.02
    action=(361340.2225818398 if r==1 else 283697.17749083746)*frac
    R=4*pi*stiff*Dp/(alpha**2*boost*action)
    phi=Dp/(alpha*R*R)
    beta=eps*eps*E6*phi**4*R*R/stiff
    delta=boost**2*Dw/Dp-1
    return dict(r=r,eps=eps,speed=speed,fraction=frac,action=action,q=q,omega=w,p=q/h,v=v,c=c,
                frequency=w-v*q/h,rest=mode(0)[0],Dparallel=Dw,Dperp=Dp,boost=boost,scalar=stiff,
                alpha=alpha,alpha_check=check,ratio_error=check/alpha-1,hessian_error=finite_Dw/Dw-1,physical_slope=-alpha/eps,
                R=R,fieldscale=phi,beta=beta,delta=delta)
def task(row):
    tests=[(.02,1),(.02,3),(.02,4),(.01,4)]

    request=''.join('%s %s %s %s\n'%(row['beta'],row['delta'],s,n) for s,n in tests)
    results=[]
    for (s,n),line in zip(tests,subprocess.check_output([exe],input=request,text=True).splitlines()):
        v=list(map(float,line.split()))
        z=dict(zip(['mu','mass','rxy','rz','peak','nonspherical','iterations','error'],v))
        z.update(h=s,order=2*(n-1))
        assert z['mu']<0 and abs(z['mass']-1)<1e-7 and z['error']<1e-8
        results.append(z)
    row['checks']=results
    z=results[-1]
    row.update(binding=-z['mu']*row['Dperp']/row['R']**2,
            rms_xy=row['R']*z['rxy'],rms_w=row['R']*z['rz']/row['boost'],
            peak_Phi=row['fieldscale']*z['peak'],mass_error=z['mass']-1,
            radial_bias=(results[0]['mu']/results[-2]['mu']-1),
            radial_error=results[-2]['mu']/z['mu']-1,
            angular_error=(results[-3]['mu']/results[-2]['mu']-1) if len(results)>2 else None)
    return row
def main():
    global exe
    jobs=[coeff(r,s,v,g) for r in (1,2) for s in (1,.25,.125,.03125) for g in (1.,.25) for v in (0,.25,.5,.68)]
    jobs+=[coeff(r,s,.9,g) for r in (1,2) for s in (.125,.03125) for g in (1.,.25)]
    with tempfile.TemporaryDirectory() as d:
        exe=Path(d)/'axis'
        subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',str(root/'axis.cpp'),'-o',exe],check=True)
        with ThreadPoolExecutor(3) as pool:rows=list(pool.map(task,jobs))
    previous=json.loads((root/'legacy.json').read_text())
    for row in rows:
        rest=next(a for a in rows if a['speed']==0 and all(a[k]==row[k] for k in ['eps','r','fraction']))
        g=row['boost'];ratio=row['binding']/rest['binding']
        old=next((a for a in previous if all(a[k]==row[k] for k in ['eps','r','fraction','speed'])),None)
        row.update(binding_ratio=ratio,free_ratio=row['frequency']/rest['frequency'],dilation_ratio=ratio*g,
                   rest_coefficient=rest['alpha']/(.001*rest['frequency']),
                   scalar_charge=row['alpha']/rest['alpha']*g,
                   perp_ratio=row['Dperp']/rest['Dperp'],parallel_ratio=row['Dparallel']/rest['Dparallel'],
                   weak_flag=row['peak_Phi']>.1,legacy=old['binding_ratio'] if old else None)
        if row['speed']==0:assert abs(row['binding_ratio']-old['binding_ratio'])<1e-10 and abs(row['binding']/old['binding']-1)<1e-8
        if row['speed']>=.68 or (row['eps']==.125 and row['fraction']==1):
            print(*(round(row[k],7) for k in ('r','eps','fraction','speed','scalar_charge','delta','beta','peak_Phi','free_ratio','binding_ratio','dilation_ratio','rest_coefficient','radial_bias')))
    for k in ('angular_error','radial_error','ratio_error','hessian_error','radial_bias'):
        print(k,max(abs(z[k] or 0) for z in rows))
    assert all(abs(z['angular_error'])<.001 and abs(z['radial_error'])<.001 and abs(z['hessian_error'])<.001 for z in rows)
    print('flagged',sum(z['weak_flag'] for z in rows))
    (root/'results.json').write_text(json.dumps(rows,indent=1)+'\n')
if __name__=='__main__': main()
