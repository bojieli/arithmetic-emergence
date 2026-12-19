from read import *
from functools import lru_cache
def check(z,smooth,reg,hop=1):
    measurements=[]
    for i in range(140*hop,157*hop+1):
        u=local(z[:,i],True)
        w=abs(u)**2
        k=np.argmax(w)
        if k<=0 or k>=len(w)-1:return np.nan,np.nan,np.nan
        a=np.arange(max(-5,-k),min(5,len(w)-1-k)+1) if smooth else np.arange(-1,2)
        l,r,_=np.polyfit(a,np.log(w[k+a]),2)
        t=-r/(2*l)
        if l>=0 or not a[0]<=t<=a[-1]:return np.nan,np.nan,np.nan
        p=np.polyval(np.polyfit(a,np.unwrap(np.angle(u[k+a])),min(3,len(a)-1)),t)
        measurements.append([(k+t+15)*dt,(i/hop-125)*dx,p])
    t,pos,p=np.array(measurements).T
    p=np.unwrap(p)
    if np.min(np.diff(t))<=0:return np.nan,np.nan,np.nan
    v,r=[np.polyfit(t,y,1)[0] if reg else np.ptp(pos)/(t[-1]-t[0]) if y is pos else (p[-1]-p[0])/(t[-1]-t[0]) for y in (pos,p)]
    return v,r,max(abs(np.diff(p)))
@lru_cache(None)
def dense(k,kap,width,hop):
    n=250*hop;x=160*np.arange(n)/n-80;q=2*np.pi*np.fft.fftfreq(n,160/n)
    P=np.fft.fft(1e-5*np.exp(-.5*(x/width)**2-1j*kap*x))
    W=np.sqrt(mass[k]**2+(c*q)**2)
    t=dt*np.arange(81)[:,None]
    return np.fft.ifft(P*(np.cos(t*W)+.55j/W*np.sin(t*W)),axis=1)
d=[]
for path in sorted(Path('../../round729/matched').glob('data[0-3]/*.dat')):
    m,k,h,kap,w,ratio=map(float,path.stem.split('_'))
    if not kap:continue
    z=np.fromfile(path,np.complex128).reshape(81,n)
    for smooth in [False,True]:
        for reg in [False,True]:
            v,r,a=check(z,smooth,reg)
            u,s,b=check(dense(k,kap,w,1),smooth,reg)
            d.append([m,h,ratio,smooth,reg,v-u,r-s,a])
            if m==0 and h==.004 and ratio==.25 and not reg:
                p,t,g=check(dense(k,kap,w,4),smooth,reg,4)
                print('analytic refined gate fit',k,kap,smooth,p-u,t-s,'max phase jump per .16',g)
d=np.array(d)
for m,h in [(0,.016),(0,.008),(0,.004),(1,.008),(2,.004)]:
 for method in [(0,0),(1,0),(1,1)]:
    a=d[(d[:,0]==m)&(d[:,1]==h)&(d[:,3]==method[0])&(d[:,4]==method[1])]
    print(m,h,method,'pass',sum(np.max(abs(a[:,5:7]),1)<=.005),len(a),'max',np.nanmax(abs(a[:,5:7]),0))
