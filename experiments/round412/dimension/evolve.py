# Radial time evolution of all 15 real fields (Y:5, psi:5 complex) in d dimensions, same finite-volume operators as radial.py.
# usage: python3 evolve.py d R h T init   with init = vac:J:W0 | stat:J0:W0:w:eps | gauss:J:W
import sys,os
os.environ.setdefault('OMP_NUM_THREADS','2')
from radial import *
d=float(sys.argv[1]);R=float(sys.argv[2]);h=float(sys.argv[3]);T=float(sys.argv[4]);init=sys.argv[5].split(':')
G=Grid(d,R,h);n=G.n;wc=G.w[:,None]
def cont(Gs,J0,W0,wt):
    Y,u=guess(Gs,J0,W0);Y=np.clip(Y,.05,None);s=newton(Gs,Y,u,J=J0,maxit=400);assert s is not None
    w=s['w'];cur=s
    while wt>0 and abs(wt-w)>1e-12:
        dw=np.clip(wt-w,-.003,.003)
        while True:
            t=newton(Gs,cur['Y'],cur['u'],w=w+dw,maxit=40)
            if t is not None and np.abs(t['u']).max()>1e-6 and np.abs(t['u']-cur['u']).max()<.3*np.abs(cur['u']).max():break
            dw/=2;assert abs(dw)>1e-7
        cur=t;w+=dw
    return cur
Y=np.ones((n,5));Yt=np.zeros((n,5))
if init[0]=='vac':
    Gs=Grid(d,100,h);s=cont(Gs,float(init[1]),float(init[2]),0)
    u=np.zeros((n,5));u[:Gs.n]=s['u'];w0=s['w'];print('# source',fmt(summary(Gs,s)))
elif init[0]=='stat':
    s=cont(G,float(init[1]),float(init[2]),float(init[3]));print('# source',fmt(summary(G,s)))
    Y=s['Y'].copy();u=s['u']*(1+float(init[4]));w0=s['w']
else:
    J=float(init[1]);W=float(init[2]);u=np.exp(-G.r[:,None]**2/(2*W*W))*vec[None];u*=np.sqrt(5*J/(m*np.sum(wc*u*u)));w0=m
pr=u.copy();pi=np.zeros((n,5));prt=np.zeros((n,5));pit=-w0*u
def force(Y,pr,pi):
    a=(Y*Y+pr*pr+pi*pi)/2;Ba=a@B;gr=Y*pr;gi=Y*pi;Cr=gr@C;Ci=gi@C;hr=pr*pr-pi*pi;hi=2*pr*pi;Dr=hr@D;Di=hi@D
    FY=-(G.KY@(Y-1))/wc-(Y*Ba+pr*Cr+pi*Ci)
    Fr=-(G.Ku@pr)/wc-(pr*Ba+Y*Cr+.25*(pr*Dr+pi*Di))
    Fi=-(G.Ku@pi)/wc-(pi*Ba+Y*Ci+.25*(pr*Di-pi*Dr))
    V=(a*Ba/2+(gr*Cr+gi*Ci)/2+(hr*Dr+hi*Di)/16).sum(1)
    return FY,Fr,Fi,V
dt=.25*h;nst=int(round(T/dt));every=max(1,int(round(5/dt)));ic=G.r<30
FY,Fr,Fi,V=force(Y,pr,pi);ph_prev=None;ph_acc=0.;tprev=0
print('# t E J J30 Y0 Ymin psimax corefreq rms',flush=True)
for st in range(nst+1):
    if st%every==0:
        y=Y-1;E=(.5*np.sum(wc*(Yt*Yt+prt*prt+pit*pit))+.5*(np.sum(y*(G.KY@y))+np.sum(pr*(G.Ku@pr))+np.sum(pi*(G.Ku@pi)))+np.sum(G.w*V))/5
        jd=(pi*prt-pr*pit).sum(1)/5;J=np.sum(G.w*jd);J30=np.sum((G.w*jd)[ic])
        k=np.argmax((pr*pr+pi*pi).sum(1));ph=np.arctan2(pi[k,0],pr[k,0]);a2=(pr*pr+pi*pi).sum(1)
        fr=float('nan')
        z=pr[k,0]+1j*pi[k,0];zt=prt[k,0]+1j*pit[k,0];fr=-(zt/z).imag if abs(z)>0 else fr
        rms=np.sqrt(np.sum(G.w*a2*G.r**2)/np.sum(G.w*a2))
        print('%.2f %.10g %.10g %.10g %.6f %.6f %.6g %.6f %.5g'%(st*dt,E,J,J30,Y[0].mean(),Y.mean(1).min(),np.sqrt(a2.max()/5),fr,rms),flush=True)
        if not np.isfinite(E):break
    Yt+=.5*dt*FY;prt+=.5*dt*Fr;pit+=.5*dt*Fi
    Y+=dt*Yt;pr+=dt*prt;pi+=dt*pit
    FY,Fr,Fi,V=force(Y,pr,pi)
    Yt+=.5*dt*FY;prt+=.5*dt*Fr;pit+=.5*dt*Fi
