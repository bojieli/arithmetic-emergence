import numpy as np
D=np.array([64,128,160,240])
mu=np.array([0,1/256,1/64,1/32,1/16,1/8,1/4,1/2,1,2])
def response(n,sigma,dx):
 k=2*np.pi*np.fft.fftfreq(n)
 M=sum(a*(1-np.cos(d*k)) for a,d in zip([73920,13860,-9240,-2464,2016,264,-231],[1,4,6,9,11,14,16]))/(4*78125)
 v=4*np.sin(2.5*k)**2
 lam=M+v/25+v*v/300
 assert lam[0]==0 and lam[1:].min()>0
 # Integrate the separable periodic heat kernel after applying the derivative.
 # This annihilates the constant source component before the long-time integral.
 t=np.exp(np.arange(-28,np.log(n*n*2),dx))
 heat=np.exp(-t[:,None]*lam[None,:]-.5*(sigma*k)**2)/n
 derivative=(heat*np.sin(k))@np.sin(k[:,None]*D)
 g=(np.exp(-mu[:,None]**2*t)*(dx*t*heat.sum(1)**2))@derivative
 return g
for sigma in [8,16]:
 a,b,c,d=[response(n,sigma,dx) for n,dx in [(1024,.1),(2048,.1),(4096,.1),(4096,.05)]]
 print('sigma',sigma,'massless normalized',d[0]*4*np.pi*D**2)
 print('box changes relative to massless',*[abs((x-y)/d[0]).max() for x,y in [(a,b),(b,c)]],'step',abs((d-c)/d[0]).max())
 assert abs((d-c)/d[0]).max()<1e-10
 for m,row in zip(mu,d/d[0]):print(sigma,m,*['<1e-10' if abs(z)<1e-10 else '%.8g'%z for z in row])
