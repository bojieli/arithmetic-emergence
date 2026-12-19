import numpy as np,sys,warnings
warnings.filterwarnings('ignore')
# Fit  phi(t) = a0 - wbar t + sum_k [ac_k cos(Om_k t)+as_k sin(Om_k t)]  and  z(t) = z0 + vbar t + same Om
# Om scanned in [0.004,0.03] (slow internal mode of the clock). Report wbar, vbar and dev=wbar*gamma(vbar)/w_rest-1.
def lsq(t,y,Om):
    cols=[np.ones_like(t),t]
    for o in Om:cols+= [np.cos(o*t),np.sin(o*t)]
    X=np.array(cols).T;c,res,_,_=np.linalg.lstsq(X,y,rcond=None);r=y-X@c;return c,r
def analyse(fn,t0,t1,verbose=False):
    f=open(fn);hd=f.readline();f.close();d=np.loadtxt(fn)
    w=float(hd.split(' w=')[1].split()[0]);t=d[:,0];m=(t>=t0)&(t<=t1)
    tt=t[m]-t[m].mean();ph=np.unwrap(np.angle(d[:,14]+1j*d[:,15]))[m];z=d[m,2]
    # linear-only
    c0,r0=lsq(tt,ph,[]);cz0,rz0=lsq(tt,z,[])
    vlin=cz0[1];dev_lin=-c0[1]/w/np.sqrt(1-vlin**2)-1
    best=None
    for Om in np.linspace(0.004,0.03,131):
        c,r=lsq(tt,ph,[Om]);cz,rz=lsq(tt,z,[Om]);s=(r**2).sum()/ (r0**2).sum()+(rz**2).sum()/(rz0**2).sum()
        if best is None or s<best[0]:best=(s,Om,c,cz,r,rz)
    s,Om,c,cz,r,rz=best
    v=cz[1];dev=-c[1]/w/np.sqrt(1-v**2)-1
    ampd=np.hypot(c[2],c[3])*Om/ w  # relative tick oscillation amplitude
    return dict(v=v,dev=dev,dev_lin=dev_lin,Om=Om,amp=ampd,res=r.std(),vlin=vlin)
if __name__=='__main__':
    t0,t1=float(sys.argv[1]),float(sys.argv[2])
    print('%-46s %8s %10s %10s %7s %9s %8s'%('run','v','dev(fit)','dev(lin)','Om','osc amp','res'))
    for fn in sys.argv[3:]:
        try:o=analyse(fn,t0,t1)
        except Exception as e:print(fn,'fail',e);continue
        print('%-46s %8.5f %10.2e %10.2e %7.4f %9.1e %8.1e'%(fn.split('/')[-1][:-4],o['v'],o['dev'],o['dev_lin'],o['Om'],o['amp'],o['res']))
