from alias import *
from scipy.interpolate import CubicSpline
# Apply distortion to disclosed R590 axial observations. Fit unchanged.
def tests():
    rng=np.random.default_rng(59602)
    for i,(x,t,D,L,R,g) in enumerate(obs()):
        spline=CubicSpline(np.arange(361),x)
        pos=np.arange(361)
        for shift,drift,split,noise in [(0,0,0,0),(.01,0,0,0),(.1,0,0,0),(.25,0,0,0),(.5,0,0,0),(0,.0001,0,0),(0,.001,0,0),(0,0,.001,0),(0,0,.01,0),(0,0,0,1e-7),(0,0,0,1e-6)]:
            y=spline(pos*(1+drift)+shift)
            y[:,0]*=1+split
            y+=rng.normal(size=y.shape)*noise
            yield (shift,drift,split,noise),y,t,D,L,R,g
if __name__=='__main__':
    c=Fit()
    results={}
    for key,x,t,D,L,R,g in tests():
        d,a,b,_,_,T,gg,ratio=robust(c,x)
        results.setdefault(key,[]).append([T-t-400,d-D,max(abs(a-L),abs(b-R)),gg/g-1])
    for key,v in results.items():
        a=np.abs(v)
        print(key,'max',np.max(a,axis=0),'median',np.median(a,axis=0),'joint time D amplitude g',sum(np.all(a<np.array([1,1,.02,.01]),axis=1)))
