from pathlib import Path
from scipy.signal import savgol_filter
from scipy.interpolate import CubicSpline
import numpy as np, sys
def score(d,r,a):
    s=Path(d)/f't{r}_{a}_250'
    q=np.loadtxt(str(s)+'_31_3.triple')
    b=np.loadtxt(str(s)+'_0_0.triple')
    t=q[:,0]
    rate=lambda x:np.polyfit(t[210:],x[210:],1)[0]
    phase=lambda x,c:-np.unwrap(np.angle(x[:,c]+1j*x[:,c+1]))
    out=[]
    for j,w in enumerate([q[:,60]/q[:,31],q[:,63]/q[:,11],q[:,62]/(q[:,31]+2*q[:,32])]):
        for c in (69,71,73):
            y=phase(q,c+17*j);z=phase(b,c+17*j)
            for width in (31,15,61):
                tau=np.r_[0,np.cumsum(np.sqrt(1-np.diff(savgol_filter(w,width,2))**2))]
                out.append((rate(y)-rate(CubicSpline(t,z)(tau)))/rate(z))
    return np.reshape(out,(3,3,3))
s=score(sys.argv[1],1,10)
for label,y in [('first strong minus standard',score(sys.argv[1],1,12)-s),('first minus second standard',s-score(sys.argv[2],2,10))]:
    print(label,'primary',y[:,0,0],'range',y.min(),y.max(),'above .001',sum(abs(y.ravel())>.001),'of',y.size)
    print(y)
