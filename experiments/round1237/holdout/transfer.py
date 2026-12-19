from launch import *
from scipy.interpolate import PchipInterpolator
import csv
c=np.sqrt(.95)
def delay(y,b,kind):
 if kind==1:
    u=np.clip(y,0,64);w=np.pi/32
    return ((b+3*b*b/8)*u-(b+b*b/2)*np.sin(w*u)/w+b*b/16*np.sin(2*w*u)/w)/(2*c)
 p=b*np.polynomial.Polynomial([0,0,0,10,-15,6])
 g=(2*p+p*p).integ()
 d=0.;start=0.
 for L in {2:[32,32],3:[40,24],4:[24,40]}[kind]:
    v=np.clip(2*(y-start)/L,0,2)
    d+=np.where(v<1,g(v),2*g(1)-g(2-v))*L/(4*c)
    start+=L
 return d
def peak(ages,times):
 i,k=np.where(times[None,:]-times[:,None]>=32-1e-10)
 return np.max(abs((np.asarray(ages)[...,k]-np.asarray(ages)[...,i])/(times[k]-times[i])-1))*1e6
print('h shape r max_path_error shape_loss analytic_loss ideal_peak max_E_drift aperture active_launch')
for key in cases():
 h,a,r,shape=key
 if not name(key).exists():continue
 data=np.load(name(key));q=data['q'];ref=data['ref'];rest=np.load(name((h,a,1,0)))['ref']
 t=q[:,0];x=q[:,23]
 D=delay(c*t-x-96,r-1,shape)
 T=t+D;X=x/c-D
 d=np.sqrt(np.diff(T)**2-np.diff(X)**2)
 path=np.r_[0,np.cumsum(d)]
 ds=.5*(q[1:,29]+q[:-1,29])*np.sqrt(.25**2-(np.diff(x)/c)**2)
 tau=np.r_[0,np.cumsum(ds)]
 geodesic=t+ref[:,6]/c
 ages=[]
 for j in (7,11):
    def phase(z):
        u=z[:,j]-1j*z[:,j+1]
        return np.unwrap(np.angle(u/u[0]))
    ages.append(PchipInterpolator(phase(rest),rest[:,0])(phase(ref)))
 max_err=max(abs(delay(c*t-ref[:,6]-96,r-1,shape)-ref[:,6]/c))
 assert max_err<1e-7
 R=q[:,33]*ref[:,18]/ref[0,18]
 print(h,shape,r,max_err,peak(T,path),peak(T,tau),peak(ages,geodesic),max(abs(ref[:,1]/ref[0,1]-1)),min(R),min(R[384:673]))
