import numpy as np,sys
from scipy.interpolate import CubicSpline
from scipy.integrate import cumulative_trapezoid
sys.path.insert(0,'../../round943/center')
from estimate import mode,phase
t=np.arange(721)
def fit(x,l,h):
    return np.polyfit(t[l:h+1],x[l:h+1],1)[0]
def study(n,q):
    key={969:'walk',990:'offset',985:'finewalk',997:'weakwalk',1000:'time',1004:'body'}
    h='.02' if n==985 else '.04'
    def read(tag):
        r=969 if n==997 and tag=='rest' else n
        f=f'../../round{r}/{key[r]}/{tag}_{q}200_{h}_720_2'
        a=np.load(f+'.npy')
        b=[]
        for k in [1,0]:
            z=mode(a[:,k])
            b.extend([phase(z),np.unwrap(np.angle(z@z[0].conj()))])
        p=np.loadtxt(f+'.txt').reshape(721,2,3,10)[:,0,1,6]
        assert abs(b[0]-p).max()<1e-8
        return np.array(b)
    rest=read('rest')
    def delta(tag):
        return np.stack([CubicSpline(r,t,extrapolate=False)(u)-t for r,u in zip(rest,read(tag))],1)
    y=.5e6*(delta('plus')-delta('minus'))
    assert np.isfinite(y[420:713]).all()
    print(n,q,'tracked overlap/projection, fixed overlap/projection, free if available')
    if n in [969,990,985]:
        def free(tag):
            d=np.fromfile(f'../../round996/neutral/{n}{tag}.dat').reshape(721,13,125)
            return cumulative_trapezoid(d[:,5].mean(1),initial=0)
        y=np.column_stack([y,.5e6*(free('plus')-free('minus'))])
    print('age',y[[420,480,580,680,712]].round(2))
    a=np.array([fit(y,l,u) for l,u in [(480,680),(480,580),(580,680),(420,712)]])
    print('odd slopes',a.round(4))
    if y.shape[1]==5:print('minus free',(a[:,:2]-a[:,4:]).round(4))
    print('sustained',np.all(a[:3]>2,0)|np.all(a[:3]<-2,0))
if __name__=='__main__':
    for q in sys.argv[2]:study(int(sys.argv[1]),q)
