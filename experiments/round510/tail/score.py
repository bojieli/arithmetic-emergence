from run import *
import csv
from functools import lru_cache
from scipy.signal import savgol_filter
from scipy.integrate import cumulative_trapezoid
@lru_cache(4)
def read(job):
 a=np.load(name(job))
 W=a['W']
 z=a['z']
 return z,W
def observe(job,side,width):
 z,W=read(job)
 if job[3]=='reverse' and side==1:W=W.conj()
 t=np.arange(len(W))
 p=(abs(W)**2).sum(axis=2)
 X=np.full(len(t),side*job[1]/2)
 def integral(y):return CubicSpline(z,cumulative_trapezoid(y,z,axis=1,initial=0),axis=1)
 def sample(f,x):
    k=np.clip(np.searchsorted(z,x)-1,0,len(z)-2)
    d=x-z[k]
    c=f.c[:,k,t]
    if len(c)==3:return c[2]+d*(c[1]+d*c[0])
    return c[3]+d*(c[2]+d*(c[1]+d*c[0]))
 def diff(f):return sample(f,X+width)-sample(f,X-width)
 a=integral(p);b=integral(p*z)
 for _ in range(6):X=diff(b)/diff(a)
 V=savgol_filter(X,41,3,deriv=1)
 X=savgol_filter(X,41,3)
 sensor=CubicSpline(z,W[:,:,0],axis=1)
 val=sample(sensor,X)
 grad=(sample(sensor.derivative(),X)/val).imag
 return X,V,np.unwrap(np.angle(val)),min(abs(val/val[0])),grad
@lru_cache(None)
def reference(tag,h,dt,T):
 z,W=read((tag*2,120 if T==320 else 0,0,'rest',h,dt,T))
 return np.unwrap(np.angle(W[:,np.argmin(abs(z+(60 if T==320 else 0))),0]))
def evaluate(job):
 p,D,j,kind,h,dt,T=job
 t=np.arange(T+1)
 for width in ([30] if T==320 else [30,40,50]):
    a=observe(job,-1,width)
    b=observe(job,1,width) if kind!='uniform' else None
    for side in [0,1] if b else [0]:
        X,V,phi,amp,grad=(a,b)[side]
        S=profiles[p[1-side]][1]/(b[0]-a[0] if b else D+0*t)
        rest=reference(p[side],h,dt,T)
        for lo,hi in ([(140,320)] if T==320 else [(150,300),(300,450),(450,600),(150,600)]):
            g=(t>=lo)&(t<=hi)
            slope=lambda y:np.polyfit(t[g],y[g],1)[0]
            integ=lambda y:slope(cumulative_trapezoid(y,t,initial=0))
            w=slope(rest);meas=slope(phi-rest)/w
            gravity=integ(-S)
            kin=integ((1-S)*(np.sqrt(1-V*V)-1))
            err=meas-gravity-kin
            pred=-(1-S)*V/np.sqrt(1-V*V)
            response=np.dot(grad[g],pred[g])/w/np.dot(pred[g],pred[g]) if b else np.nan
            acceleration=2*np.polyfit(t[g],X[g],2)[0]
            ar=acceleration/integ(S*S/profiles[p[1-side]][1])*(1-2*side)
            yield [*job,width,side,lo,hi,amp,X[-1]-X[0],max(abs(V)),ar,meas,gravity,kin,err,response]
def save():
 with open('scores.csv','w') as f:
    out=csv.writer(f);out.writerow('p D j kind h dt T width side start end amp disp vmax a_ratio measured scalar kinetic error gradient'.split())
    for ln in (2,1):
        for j in jobs(ln):
            if j[3]=='rest' or not Path(name(j)).exists():continue
            out.writerows(evaluate(j))
if __name__=='__main__':save()
