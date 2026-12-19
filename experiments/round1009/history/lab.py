import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.signal import savgol_filter
from scipy.interpolate import CubicSpline
import sys
sys.path.insert(0,'../../round957/volume')
from score import center,c
from estimate import phase,mode
def check(n,q,vol=False):
    name={969:'walk',990:'offset',985:'finewalk',1004:'body',1000:'time'}[n]
    h='.02' if n==985 else '.04'
    def read(tag):
        base=f'../../round{n}/{name}/{tag}_{q}200_{h}_720_2'
        a=np.loadtxt(base+'.txt').reshape(721,2,3,10)[:,0,1]
        z=mode(np.load(base+'.npy')[:,1])
        x=a[:,3] if not vol else center(np.load(base+'.vol.npy',mmap_mode='r'),36,2)
        return x/c,a[:,6],np.unwrap(np.angle(z@z[0].conj()))
    records=[read(tag) for tag in ['rest','plus','minus']]
    t=np.arange(721)
    for width in (49,81,121):
        def velocity(x,p,proj):
            # Fit smooth polynomial trend alongside first two shape oscillations.
            v=[]
            for j in range(400,721):
                k=np.arange(width)+min(j-width//2,len(x)-width)
                s=(k-j)/width
                a=np.vander(s,3,increasing=True)
                y=[a]
                for mult in [2,4]:
                    y.extend([a*np.sin(mult*p[k,None]),a*np.cos(mult*p[k,None])])
                v.append(np.linalg.lstsq(np.hstack(y),x[k],rcond=None)[0][1]/width)
            return np.array(v)
        r,p,m=np.array([velocity(*z) for z in records])
        factor=np.sqrt(1-r*r)
        pred=.5e6*cumulative_trapezoid((np.sqrt(1-p*p)-np.sqrt(1-m*m))/factor,initial=0)
        def ages(j):
            spline=CubicSpline(records[0][j],t)
            return .5e6*(spline(records[1][j])-spline(records[2][j]))[400:]
        a=np.column_stack([pred,ages(1)-pred,ages(2)-pred])
        def fit(l,u):
            s=slice(l-400,u-399)
            return np.polyfit(t[400:][s],a[s],1)[0]
        print(n,q,vol,width,'pred and residuals',np.array([fit(*w) for w in [(480,680),(480,580),(580,680)]]).round(3))
if __name__=='__main__':
    check(969,'m')
    check(969,'p')
    check(990,'p')
    check(990,'p',True)
