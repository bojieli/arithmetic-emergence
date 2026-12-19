import numpy as np, math,csv
from scipy.integrate import quad
from scipy.special import erf
D=np.array([64.,128.,160.,240.])
masses=np.array([0.,1/256,1/64,1/32,1/16,1/8,1/4,1/2,1,2])
hs=[1.,.5,.25,.125,.0625,0.]
num=np.array([73920,13860,-9240,-2464,2016,264,-231])
steps=np.array([1,4,6,9,11,14,16])
def symbol(k,h):
 if h==0:return k*k
 theta=k*h
 # Exact R396 polynomial quotient avoids cancellation near zero.
 P=[55520,192512,658688,962560,1093120,4587520,7827456,98304,-2703360,21626880,43253760,30277632,7569408]
 M=(2*np.sin(theta/2)**2)**4*np.polynomial.polynomial.polyval(np.cos(theta),P)/312500
 direct=sum(a*(1-np.cos(j*theta)) for a,j in zip(num,steps))/312500
 assert abs(M-direct).max()<3e-14 and M.min()>=0
 v=4*np.sin(2.5*theta)**2
 return M+(v/25+v*v/300)/(h*h)
def resp(L,sigma,h,dx,cut=12):
 # Positive frequencies paired with negative frequencies. O(tblocks L / sigma) memory.
 dk=2*np.pi/L
 k=dk*np.arange(1+math.ceil(cut/(dk*sigma)))
 if h: assert k[-1]<np.pi/h and (L/h).is_integer()
 lam=symbol(k,h)
 assert lam[0]==0 and min(lam[1:])>0
 src=np.exp(-.5*(sigma*k)**2)*2/L
 src[0]/=2
 c=k if h==0 else np.sin(k*h)/h
 b=np.sin(k[:,None]*D)
 deriv=np.column_stack((b*c[:,None],b*k[:,None]))
 t=np.exp(np.arange(-28,np.log(L*L*2),dx))
 out=np.zeros((len(masses),8))
 for i in range(0,len(t),128):
    t0=t[i:i+128]
    heat=np.exp(-t0[:,None]*lam)*src
    out+=(np.exp(-masses[:,None]**2*t0)*(dx*t0*heat.sum(1)**2))@(heat@deriv)
 return out.reshape(len(masses),2,len(D))*(4*np.pi*D**2)
def infinite(sigma,m,r):
 upper=r/(np.sqrt(2)*sigma)
 def fn(y):return 4/np.sqrt(np.pi)*y*y*np.exp(-y*y-m*m*((r/(2*y))**2-sigma**2/2))
 val,err=quad(fn,0,upper,epsabs=1e-145,epsrel=2e-12,limit=400)
 if m==0:assert abs(val-(erf(upper)-2/np.sqrt(np.pi)*upper*np.exp(-upper**2)))<1e-13
 assert err<max(1e-137,abs(val)*1e-9)
 return val
data={}
max_step=max_cut=0.
with open('values.csv','w') as f:
 w=csv.writer(f)
 w.writerow(['L','sigma','h','mass','D','centered','spectral','continuum_periodic','continuum_free','ratio_centered','ratio_spectral','ratio_continuum_periodic','ratio_continuum_free','step_diff','cutoff_diff'])
 for sigma in [8,16]:
    free=np.array([[infinite(sigma,m,r) for r in D] for m in masses])
    for L in [1024,2048,4096]:
        for h in hs[::-1]:
            v=resp(L,sigma,h,.05)
            dt=abs(v-resp(L,sigma,h,.10))
            dc=abs(v-resp(L,sigma,h,.05,14))
            max_step=max(max_step,dt.max())
            max_cut=max(max_cut,dc.max())
            data[sigma,L,h]=v
            cont=data[sigma,L,0.][:,1,:]
            for i,m in enumerate(masses):
                for j,r in enumerate(D):
                    w.writerow([L,sigma,h,m,r,*v[i,:,j],cont[i,j],free[i,j],*(v[i,:,j]/v[0,:,j]),cont[i,j]/cont[0,j],free[i,j]/free[0,j],max(dt[i,:,j]),max(dc[i,:,j])])
    print('width',sigma,'h max_centered_error max_spectral_error max_periodic_error')
    for h in hs:
        a=data[sigma,4096,h];b=data[sigma,4096,0.][:,1,:]
        print(h,abs(a[:,0,:]-b).max(),abs(a[:,1,:]-b).max(),abs(b-free).max())
    for L in [1024,2048,4096]:
        v=data[sigma,L,0.][:,1,:]
        print('volume L',L,'max abs error',abs(v-free).max(),'massless at 160',v[0,2])
    print('D=160 mu centered_h1 centered_h1/16 spectral_h1/16 continuum_periodic continuum_unbounded')
    for i,m in enumerate(masses):
        print(m,*[data[sigma,4096,h][i,j,2]/data[sigma,4096,h][0,j,2] for h,j in [(1.,0),(.0625,0),(.0625,1),(0.,1)]],free[i,2]/free[0,2])
print('max step and cutoff discrepancy',max_step,max_cut)
assert max_step<1e-10 and max_cut<1e-10
