from bands import *
from scipy.optimize import brentq
def threshold(a):
 return brentq(lambda r:peak(r,a,1)[1]-c,.001,1)
for m in mus[1:]:
 print('threshold',m,threshold(m*.25))
r=.1;a=mus[-1]*.25
k0,vm=peak(r,a,1)
N=8192
k=2*np.pi*np.fft.fftfreq(N)
G=np.exp(1j*k)-1
L=np.zeros((N,2,2),complex)
L[:,0,0]=(B+a)*abs(G)**2
L[:,0,1]=np.sqrt(a)*r*G.conj()
L[:,1,0]=np.sqrt(a)*r*G
L[:,1,1]=r*r
lam,F=np.linalg.eigh(L)
w=np.sqrt(lam[:,1])
assert np.max(abs(w-freq(abs(k),r,a,1)))<1e-12
pol=F[:,:,1]*np.sign(F[:,0,1].real)[:,None]
amp=np.exp(-.5*60**2*(abs(k)-k0)**2)
amp[N//2]=0
waves=pol*amp[:,None]
x=np.arange(N)-N//2
def spatial(f):
 y=np.fft.fftshift(np.fft.ifft(f,axis=0),axes=0)
 assert abs(y.imag).max()<1e-12
 return y.real
for t in [0,1500]:
 phase=np.sign(k)*w
 y=waves*np.exp(-1j*t*phase)[:,None]
 q=spatial(y)
 p=spatial(-1j*phase[:,None]*y)
 grad=np.roll(q[:,0],-1)-q[:,0]
 energy=.5*(np.sum(p*p,axis=1)+B*grad**2+(r*q[:,1]+np.sqrt(a)*grad)**2)
 total=energy.sum()
 energy/=total
 center=energy@x
 print(t,'energy',total,'center',center,'within180',energy[abs(x)<180].sum(),'ahead of cT',energy[x>c*t].sum(),'ahead of cT+90',energy[x>c*t+90].sum())
 if not t:
  initial=center;E0=total
  assert energy[abs(x)<180].sum()>.999
 else:
  assert abs(total/E0-1)<1e-12 and (center-initial)/t>c+.01 and energy[x>c*t].sum()>.5
  print('measured', (center-initial)/t,'maximum',vm)
