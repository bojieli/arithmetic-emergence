from score import *
from scipy.signal import periodogram
def components(p,kind):
 jobs=[(p,220,j,kind,2,.1,1100) for j in (0,1,2,-2,-1)]
 a=[];m=[]
 for job in jobs:
  X=observe(job,-1,40)[0]
  z,W=read(job);s=np.load(name(job))['mean']
  def sample(field):
   f=CubicSpline(z,field,axis=1)
   k=np.searchsorted(z,X)-1
   c=f.c[:,k,np.arange(len(X))];u=X-z[k]
   return ((c[0]*u+c[1])*u+c[2])*u+c[3]
  a.append(sample(W[:,:,0]));m.append(sample(s))
 a=np.array(a);m=np.array(m)
 d=a/a.mean(0)-1
 for name_,data in [('mean',m),('mod',d.real),('phase',d.imag),('deriv',np.gradient(d.imag,axis=1))]:
  spec=np.fft.fft(data,axis=0)/5
  for k in (1,2):
   f,P=periodogram(spec[k,300:],fs=2*np.pi,nfft=32768,window='hann',detrend='linear',return_onesided=False)
   inds=np.argsort(P)[::-1];ii=[]
   for i in inds:
    if all(abs(f[i]-f[j])>.015 for j in ii):ii.append(i)
    if len(ii)==3:break
   print(p,kind,name_,k,'rms',round(np.mean(abs(spec[k,300:])**2)**.5*1e6,3),'omega',np.round(f[ii],5),'power ratio',np.round(P[ii]/P[ii[0]],4))
for p in ('ab','cb','db'):
 for kind in ('pair','reverse'):components(p,kind)
