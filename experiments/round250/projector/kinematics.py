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
def coeff(r,eps,jwind,frac):
    speed=0.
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
    q=2*pi*jwind*eps/600
    v=mode(q)[1];speed=v/c;boost=1/sqrt(1-speed**2)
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
