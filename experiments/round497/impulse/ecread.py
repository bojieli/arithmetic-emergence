import numpy as np, glob,csv,sys
from scipy.interpolate import CubicSpline
from scipy.integrate import cumulative_trapezoid
from scipy.signal import savgol_filter
def lookup(z,y,a):
    # Local cubic on four nearest samples
    s=(a-z[0])/(z[1]-z[0])
    k=np.floor(s).astype(int); x=s-k
    assert min(k)>=1 and max(k)+2<len(z)
    i=np.arange(len(a))
    return y[i,k-1]*(-x*(x-1)*(x-2)/6)+y[i,k]*(x+1)*(x-1)*(x-2)/2-y[i,k+1]*(x+1)*x*(x-2)/2+y[i,k+2]*(x+1)*x*(x-1)/6
def analyze(name):
    style,w,D,v,h,dt,L,T=name.split('_')
    if float(v)==0:return
    zero='_'.join([style,w,'0','0',h,dt,L,T])
    r=np.load(zero);d=np.load(name);t=d['t'];z=d['z']
    a0=r['W'][:,len(z)//2];p0=np.unwrap(np.angle(a0))
    for key in (['e150','e100','track','peak','cent'] if 'e150' in d else ['peak','cent','track'] if 'track' in d else ['peak','cent']):
        x=d[key];a=lookup(z,d['W'],x);y=lookup(z,d['Y'],x);p=np.unwrap(np.angle(a))
        u=savgol_filter(x,41,3,deriv=1,delta=.5)
        u0=u.copy();u=np.clip(u,-1,1)
        tau=cumulative_trapezoid(np.sqrt(1-u*u),t,initial=0)
        for start,end in [(0,60),(60,120),(0,120),(120,240),(0,240)]:
            if float(D)+end>t[-1]:continue
            keep=(t>=float(D)+start)&(t<=float(D)+end)
            rate=lambda q:np.polyfit(t[keep],q[keep],1)[0]
            speed=rate(x)
            if max(abs(u0[t<=float(D)+end]))>=1:tau[:]=np.nan
            delta=rate(p)/rate(p0)-np.sqrt(1-speed*speed)
            err=rate(p-CubicSpline(t,p0)(tau))/rate(p0)
            amp=np.sqrt(np.mean((abs(a[keep]/a0[keep])-1)**2))
            breathing=np.std(abs(a[keep]/a0[keep]))
            shift=np.sqrt(np.mean((d['width'][keep]/r['width'][keep]-1)**2))
            resid=np.max(abs(p[keep]-CubicSpline(t,p0)(tau[keep])-p[0]+p0[0]))
            yield [w,D,v,h,dt,L,key,start,end,speed,delta,err,err/(1-np.sqrt(1-speed*speed)),amp,breathing,shift,resid,np.std(x[keep]-t[keep]*speed),np.max(abs(np.diff(p))),np.mean(y[keep]-r['Y'][keep,len(z)//2]),np.max(abs(u0[keep]))]
if __name__=='__main__':
 writer=csv.writer(sys.stdout)
 writer.writerow('w D v h dt L key start end speed delta err fraction amp breathing width phase jitter maxstep Y umax'.split())
 for name in sorted(glob.glob(sys.argv[1])):
    for row in analyze(name):writer.writerow(row)
