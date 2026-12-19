import numpy as np,sys,csv
from pathlib import Path
from functools import lru_cache
dt=1.024
L=160.
n=250
mass={1:.3594356706798569,2:.4156269377774533}
c=np.mean(np.array([.45,.65,.9,1.1,1.45])**-2)**-.5
x=L*np.arange(n)/n-L/2
q=2*np.pi*np.fft.fftfreq(n,L/n)
j=np.arange(-15,16)
def lp(w):return w*dt/(2*np.pi)*np.sinc(w*j*dt/(2*np.pi))
filt=lp(1.3)*np.exp(-.65j*j*dt)-lp(.15)*np.exp(-.075j*j*dt)
filt*=np.hanning(31)
def read(z):
    z=np.einsum('ijq,q->ij',np.lib.stride_tricks.sliding_window_view(z,31,axis=0),filt)
    w=abs(z)**2
    Z=(w*np.exp(2j*np.pi*x/L)).sum(axis=1)/w.sum(axis=1)
    pos=L/(2*np.pi)*np.unwrap(np.angle(Z))
    central=np.sum(np.fft.fft(z,axis=1)*np.exp(1j*np.outer(pos+L/2,q)),axis=1)/n
    theta=np.unwrap(np.angle(central))
    def endpoints(y):
        return [(y[k]-y[i])/((k-i)*dt) for i,k in [(1,49),(1,25),(25,49)]]
    a,b,d=endpoints(pos);r,s,t=endpoints(theta)
    return np.array([a,r,b,d,s,t,min(abs(Z)),min(abs(central))/1e-5,min(w.sum(axis=1))/max(w.sum(axis=1))])
@lru_cache(None)
def theory(k,kap,width):
    P=np.fft.fft(1.e-5*np.exp(-.5*(x/width)**2-1j*kap*x))
    W=np.sqrt(mass[k]**2+(c*q)**2)
    t=dt*np.arange(81)[:,None]
    z=np.fft.ifft(P*(np.cos(t*W)+.55j/W*np.sin(t*W)),axis=1)
    return read(z)
def plane(m,v):
    return m*np.sqrt(np.maximum(0.,1-(v/c)**2)) if abs(v)<=c else np.nan
def scan(pattern,out):
    rec={}
    for p in sorted(Path('.').glob(pattern)):
        if p.stat().st_size!=324000:continue
        a,k,h,b,w=map(float,p.stem.split('_'))
        y=np.fromfile(p,dtype=np.complex128).reshape(81,n)
        assert np.isfinite(y).all()
        assert np.max(abs(y[0]-1.e-5*np.exp(-.5*(x/w)**2-1j*b*x)))<1e-16
        rec[int(a),int(k),h,b,w]=read(y)
    with open(out+'.csv','w') as f:
        writer=csv.writer(f)
        writer.writerow('medium k h winding width v rate v_first v_last rate_first rate_last min_locality min_amp min_power v_exact rate_exact rate_plane correction rate_error_corrected dv_uniform dr_uniform dv_series dr_series'.split())
        for (a,k,h,b,w),u in sorted(rec.items()):
            z=theory(k,b,w)
            dv,dr=(u-rec.get((2,k,h,b,w),np.full_like(u,np.nan)))[:2]
            pv=plane(mass[k],u[0]);correct=z[1]-plane(mass[k],z[0])
            writer.writerow([a,k,h,b,w,*u,*z[:2],pv,correct,u[1]-pv-correct,dv,dr,*(u-z)[:2]])
    if len(rec)==0:return
    d=np.genfromtxt(out+'.csv',names=True,delimiter=',')
    for a in [0,1,2]:
        for h in np.unique(d['h'])[::-1]:
            s=d[(d['medium']==a)&(d['h']==h)]
            if not len(s):continue
            print(a,h,len(s),'max |dv,dr| vs series, vs uniform, plane error, corrected plane',*[round(np.max(abs(s[key])),8) for key in ['dv_series','dr_series','dv_uniform','dr_uniform']],round(np.max(abs(s['rate']-s['rate_plane'])),8),round(np.max(abs(s['rate_error_corrected'])),8),'min locality, amplitude, power',*[round(min(s[key]),4) for key in ['min_locality','min_amp','min_power']])
if __name__=='__main__':
    scan('cpu_data/*.dat','cpu')
    scan('data[0-3]/*.dat','gpu')
