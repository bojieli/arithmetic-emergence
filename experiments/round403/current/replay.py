exec(open('charged.py').read().split('for h in [')[0])
for h in [1,.25,.0625]:
 for l in [4,3]:
  def R(x):return D(2*x)+b[l]-4*(D(x)+a[0])
  x=roots()[0];om=np.sqrt(D(x)+a[0]);T=2*np.pi/om
  C=(2*(M(x)+a[0])+M(2*x)+b[l])*(A[:,0]**2@B[:,l])*np.sqrt(5)
  dj=J(2*x)-2*J(x)
  for n,steps in [(25,512),(25,1024),(49,2048)]:
   theta=2*np.pi*np.arange(n)/n;w=np.fft.fftfreq(n)*n
   L=np.stack([sector(r%5)[1]@np.diag(sector(r%5)[0])@sector(r%5)[1].T for r in w.round().astype(int)])
   # restore the actual cell operator independently of eigensolver signs
   L=np.stack([(np.diag(4-2*np.cos(2*np.pi*r*np.arange(5)/5))-u-u.T)/8 for r in w.round().astype(int)])
   def mat(q):return np.fft.ifft(np.einsum('rij,bjr->bir',L,np.fft.fft(q))+M(x*w)*np.fft.fft(q)).real
   def force(q):return -(1+q)*mat(q+q*q/2)-np.fft.ifft(G(x*w)*np.fft.fft(q)).real
   def cur(q,p):return -(p*np.fft.ifft(1j*J(x*w)*np.fft.fft(q)).real).mean((1,2))
   amp=np.repeat([.002,.001,.0005],4)[:,None,None]*np.tile([1,-1,1,-1],3)[:,None,None]
   phi=np.tile([1,1,-1,-1],3)[:,None,None]*np.pi/2
   def init(f):return amp*np.sqrt(5)*(A[:,0,None]*f(theta)+B[:,l,None]*f(2*theta+phi))
   q=init(np.cos);p=om*amp*np.sqrt(5)*(A[:,0,None]*np.sin(theta)+2*B[:,l,None]*np.sin(2*theta+phi))
   c0=cur(q,p);dt=T/steps;F=force(q)
   for i in range(steps):
    p+=dt/2*F;q+=dt*p;F=force(q);p+=dt/2*F
   y=((cur(q,p)-c0)/T/(amp[:,0,0]**3*np.sin(phi[:,0,0]))).reshape(-1,4)
   print(h,l,n,steps,-C*dj/8,*y.mean(1),np.max(abs(y[:,::2]-y[:,1::2])),flush=True)
