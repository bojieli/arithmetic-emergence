import numpy as np
h=2/3;dt=.05
for k in [1,2]:
 m=np.sqrt((2-2*np.cos(k*2*np.pi/5))/8)
 p=m/2; w=np.hypot(p,m)
 q=p*h/2
 wd=2*np.arcsin(.5*dt*np.sqrt(m*m+4*np.sin(q)**2*(1+np.sin(q)**2/3)/h**2))/dt
 b=m*dt/np.sin(wd*dt)
 vg=(np.sin(2*q)*(1+2*np.sin(q)**2/3)/h)*dt/np.sin(wd*dt)
 print('k m group discrete-group backward continuum discrete',k,m,p/w,vg,(1-m/w)/2,(1-b)/2)
 n=4096;x=h*(np.arange(n)-n//2)
 P=2*np.pi*np.fft.fftfreq(n,h)
 om=2*np.arcsin(.5*dt*np.sqrt(m*m+4*np.sin(P*h/2)**2*(1+np.sin(P*h/2)**2/3)/h**2))/dt
 A=np.fft.fft(np.exp(1j*p*x-.5*(x/70)**2))
 def field(t):return np.fft.ifft(A*(np.cos(om*t)-1j*m*dt/np.sin(om*dt)*np.sin(om*t)))
 for t in [1,16,64,128,240,360,480]:
  j=n//2+round((t if t>1 else 0)*p/w/h);f=field(t)
  s=np.angle(f[j+1]*f[j-1].conjugate())/(2*h)
  freq=np.angle(field(t-1)[j]*field(t+1)[j].conjugate())/2
  print(t,s,freq,s/freq,'bias',s/freq-p/w)
