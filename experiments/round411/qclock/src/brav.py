import numpy as np,sys,warnings
warnings.filterwarnings('ignore')
# Breathing-averaged tick rate. POST HOC analysis choice (not pre-registered): the instantaneous dev of a kicked
# clock oscillates at the clock's internal breathing frequency, so average dev over an integer number of periods.
# Period is taken from the dominant peak of the dev(t) series itself, then the mean over whole periods is reported.
def devseries(fn,W,S,ta,tb):
    f=open(fn);hd=f.readline();f.close();d=np.loadtxt(fn);t=d[:,0]
    w=float(hd.split(' w=')[1].split()[0]);ph=np.unwrap(np.angle(d[:,14]+1j*d[:,15]));out=[]
    for a in np.arange(ta,tb-W+1e-9,S):
        m=(t>=a)&(t<=a+W)
        if m.sum()<5: continue
        tc=t[m]-t[m].mean()
        p=np.polyfit(tc,ph[m],1);v=np.polyfit(tc,d[m,2],1)[0]
        out.append((a+W/2,v,-p[0]/w/np.sqrt(1-v*v)-1))
    return np.array(out)
for fn in sys.argv[4:]:
    o=devseries(fn,float(sys.argv[1]),25.,float(sys.argv[2]),float(sys.argv[3]))
    if len(o)<6: print(fn,'too short');continue
    y=o[:,2]-o[:,2].mean(); tt=o[:,0]
    # dominant period by least squares over a scan
    best=None
    for P in np.linspace(120,900,400):
        X=np.c_[np.ones_like(tt),np.cos(2*np.pi*tt/P),np.sin(2*np.pi*tt/P)]
        c,_,_,_=np.linalg.lstsq(X,o[:,2],rcond=None); r=((o[:,2]-X@c)**2).sum()
        if best is None or r<best[0]: best=(r,P,c)
    r,P,c=best
    # mean over the largest integer number of periods that fits
    span=tt[-1]-tt[0]; npd=int(span//P)
    if npd>=1:
        m=tt<=tt[0]+npd*P; mean=o[m,2].mean()
    else:
        m=slice(None); mean=o[:,2].mean(); npd=0
    print('%-40s v=%.5f  amp=%.2e  period=%.0f  periods_used=%d  MEAN dev=%+.2e  (offset term %+.2e)'%(
        fn.split('/')[-1][:-4],o[:,1].mean(),np.hypot(c[1],c[2]),P,npd,mean,c[0]))
