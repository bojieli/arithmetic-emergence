import numpy as np,sys,csv
from pathlib import Path
sys.path.insert(0,'../../round727/flying')
from score import read,dt,L,n,mass,c,x,q,filt
dx=L/n
def packet(k,kap,width):
    P=np.fft.fft(1e-5*np.exp(-.5*(x/width)**2-1j*kap*x))
    W=np.sqrt(mass[k]**2+(c*q)**2)
    t=dt*np.arange(81)[:,None]
    return np.fft.ifft(P*(np.cos(t*W)+.55j/W*np.sin(t*W)),axis=1)
def local(z,filtered):
    if not filtered:return z[15:66]
    return np.lib.stride_tricks.sliding_window_view(z,31,axis=0)@filt
def value(z,a):
    return z[1]+.5*a*(z[2]-z[0])+.5*a*a*(z[2]-2*z[1]+z[0])
def gate(y):
    w=abs(y)**2
    i=np.argmax(w)
    if i in (0,len(y)-1):return None
    a=.5*(w[i-1]-w[i+1])/(w[i-1]-2*w[i]+w[i+1])
    return (i+a+15)*dt,np.angle(value(y[i-1:i+2],a))
def gates(z,filtered):
    # Only the final two numbers from each counter are passed to this aggregator.
    a=[gate(local(z[:,i],filtered)) for i in range(140,158)]
    if any(u is None for u in a):return np.nan,np.nan,'edge',np.nan
    t,p=np.array(a).T
    p=np.unwrap(p)
    if np.any(np.diff(t)<=0):return np.nan,np.nan,'order',np.nan
    mx=max(abs(np.diff(p)))
    if mx>=np.pi:return np.nan,np.nan,'alias',mx
    return dx*17/(t[-1]-t[0]),(p[-1]-p[0])/(t[-1]-t[0]),'ok',mx
def follow(z,filtered):
    def query(i,t):return local(z[:,i],filtered)[t]
    i0=125
    for _ in range(20):
        j=np.argmax(abs(query(np.arange(i0-1,i0+2),0))) -1
        if j==0:break
        i0+=j
    else:return np.nan,np.nan,'boot',np.nan
    xx=[];values=[];clamps=0
    for t in range(51):
        off=np.arange(-3,4)
        u=query(i0+off,t)
        a,b,_=np.polyfit(off,np.log(abs(u)**2),2)
        if a>=0:return np.nan,np.nan,'flat',np.nan
        r=-b/(2*a)
        clamps+=int(abs(r)>2)
        r=np.clip(r,-2.,2.)
        j=int(np.rint(r))
        xx.append((i0+r-125)*dx)
        values.append(value(u[2+j:5+j],r-j))
        i0+=j
    ph=np.unwrap(np.angle(values))
    return (xx[49]-xx[1])/(48*dt),(ph[49]-ph[1])/(48*dt),'clamp' if clamps else 'ok',clamps
def rest(z,filtered):
    p=np.unwrap(np.angle(local(z[:,125],filtered)))
    return 0.,(p[49]-p[1])/(48*dt),'ok',0.
def evaluate(z,k,r):
    yield 'centroid',(*read(z)[:2],'ok',0.)
    for use in [True,False]:
        label='' if use else '_raw'
        yield 'gates'+label,(gates(z,use) if r else rest(z,use))
        yield 'follow'+label,follow(z,use)
def run():
    archive={}
    for path in sorted(Path('../../round729/matched').glob('data[0-3]/*.dat')):
        m,k,h,kap,w,ratio=map(float,path.stem.split('_'))
        z=np.fromfile(path,np.complex128).reshape(81,n)
        r=round(kap/mass[k],3)
        for kind,v in evaluate(z,k,r):
            archive[int(m),int(k),h,ratio,r,kind]=v
        if (3,k,0.,0.,r,'centroid') not in archive:
            for kind,v in evaluate(packet(k,kap,w),k,r):
                archive[3,int(k),0.,0.,r,kind]=v
    with open('scores.csv','w') as f:
        out=csv.writer(f)
        out.writerow('medium k h dt_h winding mode status diagnostic speed rate rest_ratio finite_speed finite_rate finite_ratio dv dr dratio geom_error speed_vs_centroid rate_vs_centroid'.split())
        for (m,k,h,a,r,kind),(v,omega,status,diag) in sorted(archive.items()):
            pred=archive[3,k,0.,0.,r,kind]
            ref=archive[m,k,h,a,0.,kind][1]
            p0=archive[3,k,0.,0.,0.,kind][1]
            u=archive[m,k,h,a,r,'centroid']
            pred_ratio=pred[1]/p0
            geom=np.sqrt(1-(v/c)**2) if abs(v)<=c else np.nan
            out.writerow([m,k,h,a,r,kind,status,diag,v,omega,omega/ref,*pred[:2],pred_ratio,v-pred[0],omega-pred[1],omega/ref-pred_ratio,omega/ref-geom,v-u[0],omega-u[1]])
if __name__=='__main__':run()
