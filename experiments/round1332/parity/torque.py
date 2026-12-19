from probe import *
pairs=np.loadtxt('carriers.txt').reshape(8,4,125)
# Generator on the five z labels, constructed independently by transforming the basis.
def gen(u):
 v=u.reshape(-1,25,5)
 return np.fft.ifft(np.fft.fft(v,axis=2)*(1j*np.fft.fftfreq(5)*5),axis=2).real.reshape(-1,125)
for amp in [0,.15]:
 for i,t in enumerate(pairs[:6]):
  a,q=t[0]+1j*t[1],t[2]+1j*t[3]
  # Take unit positive central coefficient. Test uniform and ordinary-modulated backgrounds.
  theta=np.arange(32)*2*np.pi/32
  b=1+amp*a.real
  u=b+2*(np.exp(1j*theta[:,None])*q).real
  F=-.5*u*((u*u)@M)
  h=gen(u)
  # derivative of the potential generator along F/2
  dF=-.25*F*((u*u)@M)-.5*u*((u*F)@M)
  y=(gen(F/2)*F+h*dF).mean(axis=1)
  fifth=(y*np.exp(-5j*theta)).mean()
  w=M@(q*q)
  predicted=1.25j*np.mean(q*w*(b*w/2+q*(M@(b*q))))
  if not amp:assert abs(predicted-1.25j*poly(q))<1e-12
  if i in [4,5]:assert abs(fifth)<1e-12
  print(amp,i,abs(fifth),abs(predicted),abs(fifth-predicted),y.mean())
  assert abs(fifth-predicted)<1e-12
