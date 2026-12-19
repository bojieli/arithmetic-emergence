import numpy as np,csv
from scipy.special import roots_hermitenorm,roots_genlaguerre
m=.41562694;t=np.arange(200,901)
def measure(y):
 return np.polyfit(t,np.unwrap(np.angle(y)),1)[0],min(abs(y))
def observables(L,d,k,n,alpha):
 u,a=roots_hermitenorm(n);a=a/a.sum()
 if d>1:
  q,b=roots_genlaguerre(n//2,(d-3)/2);b=b/b.sum()
 else:q,b=np.array([0.]),np.array([1.])
 w0=np.hypot(m,k);v=k/w0;g=w0/m
 p=np.exp(1j*alpha)
 s=u[None,:]**2+2*q[:,None];weight=(a[None,:]*b[:,None])
 x=k+p*u[None,:]/L;y=2*q[:,None]*(p/L)**2
 z=np.sqrt(m*m+x*x+y)-v*x
 c=p**d*weight*np.exp((1-p*p)*s/2)
 good=abs(c)>1e-15;z=z[good];c=c[good]
 chunk=np.arange(0,701,32);field=np.zeros(701,complex)
 for i in chunk:
  field[i:i+32]=np.exp(1j*t[i:i+32,None]*z)@c
 x=k+u[None,:]/np.sqrt(2)/L;y=q[:,None]/L**2
 w=np.sqrt(m*m+x*x+y)
 vbar=np.sum(weight*x/w)
 var=np.sum(weight*((x/w-vbar)**2+y/w**2))
 ratio=np.sqrt(1+900**2*var/(d*L**2/2))
 approx=np.exp(1j*t*m/g)*(1-1j*t/(m*g**3*L**2))**(-.5)*(1-1j*t/(m*g*L**2))**(-(d-1)/2)
 return *measure(field),*measure(approx),ratio
def score(L,d,n,alpha):
 a,b=[observables(L,d,k,n,alpha) for k in [0,m/2]]
 return np.array([(b[0]/a[0]-1/np.sqrt(1.25))*1e6,min(a[1],b[1]),(b[2]/a[2]-1/np.sqrt(1.25))*1e6,min(a[3],b[3]),a[4],b[4]])
with open('gaussian.csv','w') as f:
 writer=csv.writer(f);writer.writerow('d L0 setup L ppm amp approx_ppm approx_amp rest_RMS motion_RMS err_ppm err_amp pass'.split())
 for d in range(1,6):
  for L0 in [17.25,26.2,50.,70.]:
   for setup,L in [('width',L0),('rms',L0*np.sqrt(3/d))]:
    x=score(L,d,80,np.pi/5);y=score(L,d,156,np.pi/6)
    err=abs(x-y)[:2]
    result=[d,L0,setup,L,*y,*err,int(abs(y[0])<=500 and y[1]>.05)]
    writer.writerow(result)
    print(d,L0,setup,y.round(5),err,result[-1],flush=True)
