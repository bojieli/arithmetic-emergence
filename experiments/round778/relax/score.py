from pathlib import Path
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.signal import find_peaks
def load(tag):
 a=np.fromfile(tag+'.raw').reshape(-1,135)
 assert np.array_equal(a[:,0],np.arange(len(a)))
 s=np.fromfile(tag+'.snap').reshape(-1,125,100)
 assert len(s)==1+(len(a)-1)//100
 return a,s
def integ(x):return .5*(x[0]+x[-1])+x[1:-1].sum()
def run(tag):
 a,s=load(tag)
 ref=np.fromfile('W.bin',offset=2500).reshape(2,125,801)[0,:,1:101]
 mu=ref.mean(0)
 def h1(q):return np.einsum('...ijr,j->...ir',q.reshape(*q.shape[:-2],25,5,100),np.exp(-4j*np.pi*np.arange(5)/5))/5
 v=h1(ref)
 S=h1(s)
 # L2 relative defect and cosine law in transformed 3D norm
 neutral=np.linalg.norm(s.mean(1)-mu,axis=1)/np.linalg.norm(mu)
 ip=abs((S*v.conj()).sum((1,2)))
 vv=np.linalg.norm(v)
 ss=np.linalg.norm(S,axis=(1,2))
 fidelity=ip/(vv*ss)
 defect=np.sqrt(np.maximum(0,ss**2+vv**2-2*ip))/vv
 t=a[:,0]; z=a[:,1]+1j*a[:,2];phi=np.unwrap(np.angle(z));n=len(a)-1
 print(tag,'t E100 E150 width neutral_rel carrier_defect fidelity')
 for j in (0,100,200,300,500,1000,2500,5000,10000,15000,20000):
    if j<=n:print(j,*['%.8g'%x for x in [*a[j,5:8],neutral[j//100],defect[j//100],fidelity[j//100]]])
 print('window E100mean E100sd width widthsd mu musd freq phase_sd relampsd scalar_distance carrier_defect fidelity outward neutral E150drop')
 intervals=[(0,500),(500,2000),(2000,5000),(5000,10000),(10000,15000),(15000,20000),(10000,20000)]
 for p,q in intervals:
    if q>n:continue
    j=slice(p,q);k=slice(p//100,q//100)
    w,b=np.polyfit(t[j],phi[j],1)
    print(p,q,*['%.10g'%x for x in [a[j,5].mean(),a[j,5].std(),a[j,7].mean(),a[j,7].std(),a[j,3].mean(),a[j,3].std(),w,np.std(phi[j]-w*t[j]),np.std(abs(z[j]))/np.mean(abs(z[j])),neutral[k].mean(),defect[k].mean(),fidelity[k].mean(),integ(a[p:q+1,8]),integ(a[p:q+1,9]),a[p,6]-a[q,6]]])
 if n>=20000:
    w,b=np.polyfit(t[5000:10000],phi[5000:10000],1)
    dp=phi[10000:]-w*t[10000:]-b
    print('withheld phase rms max end',np.mean(dp**2)**.5,abs(dp).max(),dp[-1])
    if tag=='zero':
        weak,_=load('weak')
        checks=[a[10000:,5].mean()>.9*a[0,5],a[15000:20000,5].mean()/a[10000:15000,5].mean()>.99,abs(np.polyfit(t[10000:],phi[10000:],1)[0]-.407)<.001,abs(a[10000:,7].mean()/weak[10000:,7].mean()-1)<.15,np.mean(neutral[100:]**2)**.5<.15]
        print('gates',list(map(bool,checks)),all(checks))
 if tag=='archive':
    old=np.loadtxt('../../round657/leak/weak_0_.05.txt',max_rows=5)
    print('R657 match',np.max(abs(a[::5000,4:7]-old[:,5:8]*4*np.pi)))
 np.savetxt(tag+'.csv',np.column_stack((a[::100,:8],neutral,defect,fidelity)),delimiter=',',header='time,re,im,mu,E50,E100,E150,width,mu_defect,carrier_defect,fidelity',fmt='%.10g')
if __name__=='__main__':
 for tag in ('zero','weak','coarse','common','archive','lin'):run(tag)
