import numpy as np
import csv, sys
from scipy.optimize import brentq
sys.path.insert(0,'../../round411/qclock/src')
from bld import one

axis=np.array([1.,0.,0.])
def arrival(h,d,carrier=.25,relay=0.,points=501):
    # Plane fronts normal to d, analytic signal with Gaussian spectrum.
    L=np.linalg.norm(d)
    k=np.linspace(carrier-.14,carrier+.14,points)
    weights=np.exp(-.5*((k-carrier)/.02)**2)
    q=k[:,None]*h*(d/L)[None,:]
    omega=np.sqrt((4*np.sin(q/2)**2*(1+np.sin(q/2)**2/3)).sum(axis=1))/h
    om=omega-k*relay
    def grad(t):
        z=weights*np.exp(1j*(k*L-om*t))
        return np.real(z.sum().conjugate()*np.dot(-1j*om,z))
    center=L/(1-relay)
    assert grad(center-5)>0>grad(center+5)
    return brentq(grad,center-5,center+5,xtol=1.e-12)

def clocks(h,start):
    return {(b,v):one('../../round411/qclock/results/bld/B_b%.1f_v%.1f_h%g_dt0.05.txt'%(b,v,h),start,228)
        for b in [1.,1.2] for v in [.3,.5]}

def cal(row):
    return (1-(row['tick']/row['w'])**2)/row['vfit']**2

def score(h,start,speed):
    rows=clocks(h,start)
    mixed=.5*(speed**-2+cal(rows[1.,.3]))
    errs=[]
    for (b,v),r in rows.items():
        measured=r['tick']/r['w']
        vals=[measured/np.sqrt(1-coeff*r['vfit']**2)-1 for coeff in (speed**-2,mixed,0,cal(rows[b,.3]))]
        diff=(228-start)*r['w']*(measured-np.sqrt(1-mixed*r['vfit']**2))
        clockout.writerow([h,start,b,v,r['vfit'],measured,r['phres'],*vals,diff])
        if (b,v)!=(1.,.3):errs.append(vals)
    errs=np.array(errs)
    print('clock',h,start,'joint c',mixed**-.5,'max abs link/joint/absolute',*abs(errs[:,:3]).max(axis=0),'per-profile max at .5',max(abs(errs[[0,2],3])))
    return mixed

def echo(h,k,n):
    def read(t):
        r=.3
        hit=t+arrival(h,(300+r*t)*axis,k,r,n)
        return hit+arrival(h,(300+r*hit)*axis,k,0.,n)
    return 200/(read(200)-read(0))

def triangle(h,angle,speed):
    s,c=np.sin(angle),np.cos(angle)
    xyz=np.array([[0.,0.,0.],[300.,0.,0.],[0.,400.,0.]])@np.array([[c,s,0],[-s,c,0],[0,0,1]])
    offsets=np.array([12.,-20.,7.])
    stamps={(i,j):arrival(h,xyz[i]-xyz[j])+offsets[j]-offsets[i] for i in range(3) for j in range(3) if i!=j}
    e=[(0,1),(1,2),(2,0)]
    sync=sum(.5*(stamps[i,j]-stamps[j,i]) for i,j in e)
    assert abs(sync)<1.e-7
    return sync,max(abs(.5*(stamps[i,j]+stamps[j,i])*speed/np.linalg.norm(xyz[i]-xyz[j])-1) for i,j in e)

def rotate(w):
    R=200.
    def dt(sign):
        return brentq(lambda t:t-2*R*abs(np.sin((sign*2*np.pi/3+w*t)/2)),0,2*R)
    delay=3*(dt(1)-dt(-1))
    return delay,4*w*3*np.sqrt(3)/4*R**2

with open('clocks.csv','w') as f,open('signals.csv','w') as g:
    clockout=csv.writer(f)
    clockout.writerow('h start b vnom vfit rate phase_std link_error joint_error absolute_error profile_error phase_difference'.split())
    signals=csv.writer(g)
    signals.writerow('h k orientation delay range_error echo_ratio echo_error'.split())
    for h in (1.,.5,.25):
        speed=300/arrival(h,300*axis)
        print('link',h,speed)
        mixed=score(h,100,speed)
        score(h,0,speed)
        for angle in (0.,.53):
            print('triangle',angle,*triangle(h,angle,speed))
        for k in (.25,.5):
            ratio=echo(h,k,501)
            assert abs(ratio-echo(h,k,1001))<1.e-10
            predicted=(speed-.3)/(speed+.3)
            errs=[]
            for label,d in zip(['axis','face','body'],[axis,np.array([1.,1.,0.]),np.ones(3)]):
                dist=300*d/np.linalg.norm(d)
                delay=arrival(h,dist,k)
                assert abs(delay-arrival(h,dist,k,points=1001))<1.e-8
                err=speed*delay/300-1
                signals.writerow([h,k,label,delay,err,ratio,ratio/predicted-1])
                errs.append(err)
            print('k',k,'range',*errs,'echo',ratio/predicted-1)
for w in [0.,.0001,-.0001]:print('rotation',w,*rotate(w))
