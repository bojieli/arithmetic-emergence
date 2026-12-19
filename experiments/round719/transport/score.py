import numpy as np
from scipy.optimize import minimize_scalar
c=np.array([.45,.65,.9,1.1,1.45]);ce=1/np.sqrt(np.mean(c**-2))
print('effective',ce)
def freq(y):
 t=.1*np.arange(len(y));z=y*np.hanning(len(y))
 a=abs(np.fft.rfft(z,32768));dw=20*np.pi/32768
 m=np.argmax(a)
 return minimize_scalar(lambda w:-abs(z@np.exp(-1j*w*t)),bounds=((m-1)*dw,(m+1)*dw),method='bounded',options={'xatol':1e-12}).x
def bloch(h,k,f,m):
 K=np.zeros((25,25),complex)
 for x in range(5):
  for i in range(5):
   b=5*x+i
   for a,phase,w in [(5*((x+1)%5)+i,np.exp(1j*k*h),c[(i+(0 if f else x))%5]**2/h**2),(5*x+(i+1)%5,1,1/8)]:
    K[b,b]+=w;K[a,a]+=w;K[b,a]-=w*phase;K[a,b]-=w*phase.conjugate()
 l,V=np.linalg.eigh(K)
 inp=np.cos(2*np.pi*m*np.arange(25)/5)
 coeff=(inp[:5]@V[:5])* (V.conj().T@inp)/(inp[:5]@inp[:5])
 dt=h/2
 w=2*np.arcsin(dt*np.sqrt(l)/2)/dt
 # exactly sample the projected linear signal, including time aliases
 y=(np.cos(.1*np.arange(4001)[:,None]*w)@coeff.real)
 return freq(y),np.sort(abs(coeff))[-2:]
for f in [0,1]:
 for hh in ['.05','.025','.0125']:
  h=float(hh);a=np.loadtxt(str(f)+'_'+hh+'.txt')
  assert np.array_equal(a[:,0],np.arange(4001)/10) and np.all(np.isfinite(a))
  out=[]
  for j in range(9):
   k=2*np.pi*[2,5,9][j//3]/40;m=j%3
   w=freq(a[:,j+1]);u=freq(a[:,j+10]);v,p=bloch(h,k,f,m)
   speed=lambda w:np.sqrt(max(0,w*w-(2-2*np.cos(2*np.pi*m/5))/8))/k
   out.append([speed(w),speed(u),abs(w-v),p[0],p[1],w])
  z=np.array(out)
  print('fixed',f,hh,'max speed error',abs(z[:,:2]-ce).max(0),'max omega-vs-Bloch',z[:,2].max())
  if hh=='.0125':print(z)
