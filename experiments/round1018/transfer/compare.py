import numpy as np,sys
from scipy.interpolate import CubicSpline
sys.path.insert(0,'../../round957/volume')
from score import center,demod,c

def measure(q,j,vol,screened):
    def record(law):
        base=f'{law}_{q}200_.04_960_2'
        if law=="rest":base="../../round998/arithreturn/"+base
        elif not screened:base="../../round1006/screenreturn/"+base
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
if __name__=='__main__':

    point=10943.13684

    for j,vol in [(1,False),(1,True),(0,False),(2,False)]:
        a,b=np.array([ [measure(q,j,vol,flag) for q in 'lp'] for flag in [False,True]])
        x,y=a[:,:,-1].mean(1),b[:,:,-1].mean(1)
        d=y-x
        odd=((b[:,0,-1]-b[:,1,-1])-(a[:,0,-1]-a[:,1,-1]))/2
        print('change odd even',odd,d,'pass',abs(odd+1127.721)<225.54,abs(d+3.882)<100)
        print('projected-wave age minus R1011',b[:,:,-1]-[7993.77009,7951.81576])
        for i,sgn in enumerate([1,-1]):
            x,y,v,g=b[:,i].T
            print(j,vol,sgn,'motion',max(abs(x/(sgn*1.52976810)-1))<.05,max(abs(y))<.03,max(abs(v))<.00005,
                  'age',max(abs(g/point-1))<.15,np.ptp(g)/point<.1)
