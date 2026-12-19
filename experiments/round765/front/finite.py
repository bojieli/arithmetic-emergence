from fit import *
import sys
sys.path.insert(0,'../../round759/zero')
from init import profile
from scipy.ndimage import gaussian_filter1d
def width():
 Q,U=profile(); U-=U.mean(axis=(1,2),keepdims=True)
 r=np.arange(U.shape[-1])*.02*c
 y=np.arange(5)
 w=abs((U[0]*np.exp(4j*np.pi*y[None,:,None]/5)).mean(axis=1))**2
 w=w.mean(axis=0)*r*r*np.clip((96-r)/16,0,1)**0
 win=np.clip((96-r)/16,0,1);w*= (win**3*(10-15*win+6*win**2))**2
 w/=w.sum()
 return r/c,w
def blur(f,pad=1):
 r,w=width()
 j=np.arange(-140,141)
 weights=np.sum(w[None,:]*np.clip(r[None,:]+.5-abs(j[:,None]),0,1)/(2*np.maximum(.5,r[None,:])),axis=1)
 # bins near origin
 weights/=weights.sum()
 return np.convolve(np.r_[np.zeros(140),f,np.full(140,pad)],weights,'valid')
def tone(y):
    y=y[-115:]
    x=(y-y.mean())*np.hanning(len(y))
    m=np.abs(np.fft.rfft(x,8192));return 8192/(np.argmax(m[100:])+100)
def extra(D,y,g):
 X,Z=basis(D,g)
 tau=round(D/c)
 windows2=[(tau-40,tau+40),(390,440)]
 tsel=t>=tau-80
 # trends across overlapping 33-frame intervals, use local line and nuisance
 sample=list(range(tau-70,425,4))
 def window(z,idx):
    return local(z,(idx-16,idx+16))[1]
 F=np.array([[window(z,i) for z in (X,Z,y)] for i in sample])
 u,v,d=F.T
 m=np.column_stack((u,v))
 coef=np.linalg.lstsq(m,d,rcond=None)[0]
 b=np.linalg.lstsq(u[:,None],d,rcond=None)[0]
 rms=lambda z:np.sqrt(np.mean(z*z))*1000
 out=[X[-1],Z[-1],rms(d-u-v),rms(d-u),rms(d-v),*coef,rms(d-m@coef),b[0],rms(d-u*b[0]),np.linalg.cond(m)]
 for w in windows2:
    out.extend([local(z,w)[2]*1e6 for z in (X,Z,y)])
 return out
if __name__=='__main__':
 r,w=width()
 print('rms radius',(w@((r*c)**2))**.5,'time rms',np.sqrt(w@(r*r)/3))
 print('h law D R emptyh filter endpoint front grad RMSvelocity both front gradient fitted-front fitted-gradient fitted-rms frontOnly fitted-rms condition accelerationFrontWindow front gradient observed accelerationLateWindow front gradient observed')
 for q,h,law,D,R,actual,y,f,g,d,r in packages():
    if q=='760' or (q=='758' and law=='tour'):continue
    if R!=36 and h=='.08':continue
    for tag,F in [('point',g),('body',blur(g)),('body10',gaussian_filter1d(g,10)),('body30',gaussian_filter1d(g,30))]:
        print(h,law,D,R,actual,tag,fmt(y[-1],*extra(D,y,F)))
