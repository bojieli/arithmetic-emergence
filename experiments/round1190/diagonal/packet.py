from maxima import *
from scipy.fft import ifftn
N=192;r=.5;a=.25*mus[-1]
k0,vmax=peak(r/np.sqrt(3),a,1)
# Build one half of a real packet. The conjugate half is added by taking real parts.
freqs=2*np.pi*np.fft.fftfreq(N)
x=np.arange(N)-N//2
def evolve(width):
 ix=np.flatnonzero((freqs>0)&(np.abs(freqs-k0)<9/width))
 k=np.meshgrid(*[freqs[ix]]*3,indexing='ij',sparse=True)
 D=[np.exp(1j*t)-1 for t in k]
 d2=sum(abs(g)**2 for g in D)
 tr=r*r+(B+a)*d2
 w=np.sqrt(.5*(tr+np.sqrt(tr**2-4*B*r*r*d2)))
 ratio=np.sqrt(a)*r/(w*w-r*r)
 amp=np.exp(-.5*width**2*sum((t-k0)**2 for t in k))/np.sqrt(1+ratio**2*d2)
 def norm(z):
  arr=np.zeros((N,)*3,complex)
  arr[np.ix_(ix,ix,ix)]=z
  q=ifftn(arr,overwrite_x=True).real
  return q*q
 for t in [0,70]:
  f=amp*np.exp(-1j*t*w)
  E=norm(-1j*w*f)
  for g in D:
   y=g*f*ratio
   E+=norm(-1j*w*y)
   E+=B*norm(g*f)
   E+=norm(r*y+np.sqrt(a)*g*f)
  total=E.sum()
  p=np.fft.fftshift(E.sum(axis=(1,2)))/total
  mean=p@x*np.sqrt(3)
  tail=p[abs(x)>90].sum()
  print(width,t,'mean',mean,'total',total,'outer per axis',tail,'sd',np.sqrt(p@((x-p@x)**2)))
  if t==0:init=mean;E0=total
  else:
   velocity=(mean-init)/t
   print('velocity',velocity,'error',velocity-vmax)
   assert abs(total/E0-1)<1e-12
   assert velocity>c+.005 and abs(velocity-vmax)<.01
for width in [10,13]:evolve(width)
