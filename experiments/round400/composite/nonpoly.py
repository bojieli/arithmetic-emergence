from sums import *
from scipy.fft import irfftn
n=int(sys.argv[1])
v=symbol(2*np.pi*np.fft.fftfreq(n))
C=v[:,None,None]+v[None,:,None]+v[None,None,:n//2+1]
C[0,0,0]=np.inf
np.reciprocal(C,out=C)
R=irfftn(C,workers=4)
del C
var=R[0,0,0]
R/=var
np.clip(R,-1,1,out=R)
# Z=Q/sqrt(var). Covariance of Z, sin Z, sign Z, cos Z, abs Z.
obs=[lambda x:x,lambda x:np.sinh(x)/np.e,lambda x:np.arcsin(x)*2/np.pi,lambda x:2*np.sinh(x/2)**2/np.e,lambda x:(x*np.arcsin(x)-x*x/(1+np.sqrt(1-x*x)))*2/np.pi]
linear=np.array([1,np.exp(-.5),np.sqrt(2/np.pi),0,0])
reduced=np.zeros((5,n))
for f in range(5):
 for i in range(0,n,8):
    reduced[f]+=obs[f](R[i:i+8]).sum((0,1))
spectra=np.fft.rfft(reduced).real
for j in [1,2,4,8]:
 k=2*np.pi*j/n
 z=spectra[:,j]*var*k*k
 print(n,j,*z,'residual',*(z-z[0]*linear**2))
 assert abs(z[0]-k*k/v[j])<1e-7
