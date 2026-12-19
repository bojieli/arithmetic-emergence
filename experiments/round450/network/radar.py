import numpy as np
from scipy.optimize import brentq
from scipy.interpolate import CubicSpline
import re,csv

def delay(h,k0,L,v):
    k=np.linspace(k0-.14,k0+.14,501)
    g=np.exp(-.5*((k-k0)/.02)**2)
    s=np.sin(k*h/2)
    w=2*s*np.sqrt(1+s*s/3)/h
    def deriv(t):
        z=g*np.exp(1j*(k*L-w*t))
        return np.real(z.sum().conjugate()*np.dot(-1j*(w-v*k),z))
    assert deriv(L-5)>0>deriv(L+5)
    return brentq(deriv,L-5,L+5)

with open('radar.csv','w') as f:
    out=csv.writer(f)
    out.writerow('h k b vnom vradar vcoord rate_error midpoint_max_error'.split())
    for h in (1.,.5,.25):
        c=300/delay(h,.25,300,0)
        for k in (.25,.5):
            errors=[]
            for b in (1.,1.2):
                for v in (.3,.5):
                    file='../../round411/qclock/results/bld/B_b%.1f_v%.1f_h%g_dt0.05.txt'%(b,v,h)
                    with open(file) as fd:
                        w=float(re.search(' w=([0-9.]+)',next(fd))[1])
                    a=np.loadtxt(file)
                    z=CubicSpline(a[:,0],a[:,2])
                    phase=np.unwrap(np.angle(a[:,14]+1j*a[:,15]))
                    t=np.arange(100.,229.,4.)
                    x=300+z(t)
                    send=t-np.array([delay(h,k,r,speed) for r,speed in zip(x,z(t,1))])
                    receive=t+np.array([delay(h,k,r,0) for r in x])
                    tm=.5*(send+receive)
                    xm=.5*c*(receive-send)
                    vel=np.polyfit(tm,xm,1)[0]
                    rate=-np.polyfit(tm,np.interp(t,a[:,0],phase),1)[0]/w
                    err=rate/np.sqrt(1-(vel/c)**2)-1
                    errors.append(abs(err))
                    out.writerow([h,k,b,v,vel,np.polyfit(t,x,1)[0],err,max(abs(tm-t))])
            print('h k max error',h,k,max(errors))
