import numpy as np,sys
from scipy.interpolate import CubicSpline
sys.path.insert(0,'../../round957/volume')
from score import center,demod,c

def measure(q,j,vol):
    def record(law):
        base=f'{law}_{q}200_.04_960_2'
        a=np.loadtxt(base+'.txt').reshape(961,2,3,10)[:,0,j]
        x=center(np.load(base+'.vol.npy',mmap_mode='r'),[28,36,42][j],2) if vol else a[:,3]
        return demod(x/c,a[:,6])[0],a[:,6]
    t=np.arange(961)
    x,p=record('rest')
    cal=CubicSpline(p,t,extrapolate=False)
    def delta(tag):
        u,v=record(tag)
        d=u-x
        s=cal(v[880:])-t[880:]
        # A positive gain can take the final phase beyond the rest table.
        assert np.isfinite(s[:-1]).all()
        if np.isnan(s[-1]):
            s[-1]=(v[-1]-p[-1])/(p[-1]-p[-2])
            assert 0<s[-1]<.5
        return [d[450],d[-1],np.polyfit(t[800:],d[800:],1)[0],s.mean()*1e6]
    m=np.array([delta(tag) for tag in ('plus','minus')])
    print(q,j,vol,'plus/minus',m,'even',m.mean(0),'odd',(m[0]-m[1])/2)
    return m
for j,vol in [(1,False),(1,True),(0,False),(2,False)]:
 a=measure('p',j,vol)
 o=(a[0]-a[1])/2
 print('sign pass',o[1]>0,o[2]>0,'accuracy',abs(o[1]-.04490)<.03,abs(o[2]-.00009149)<5e-5)
