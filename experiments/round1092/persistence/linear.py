import numpy as np
from scipy.linalg import eig,inv
from scipy.fft import fft,ifft,fftfreq
h=1.25;dt=.05;T=900;v=.5;m=.41562693777745313
r=np.arange(1+int(np.ceil((T+96)/h)))*h
z=h*np.arange(-int(np.ceil((1.5*T+96)/h)),1+int(np.ceil((1.5*T+96)/h)))
H=np.eye(len(r));H[-2:]=0
A=np.zeros_like(H)
A[0]=2*(32*H[1]-30*H[0]-2*H[2])
for i in range(1,len(r)-2):
 a,b,c,d=H[abs(i-2)],H[i-1],H[i+1],H[i+2]
 A[i]=-a-d+16*(b+c)-30*H[i]+(a-d+8*(c-b))/i
lam,U=eig(-A[:-2,:-2]/(12*h*h));V=inv(U)
print('radial spectral',lam.real.min(),abs(lam.imag).max(),np.linalg.cond(U),flush=True)
k=2*np.pi*fftfreq(len(z))
D=(30-32*np.cos(k)+2*np.cos(2*k))/(12*h*h)
theta=2*np.arcsin(dt*.5*np.sqrt(m*m+lam[:,None]+D))
x,y=np.indices((5,5));idx=np.arange(25);opp=(5*((-x)%5)+(-y)%5).ravel()
lookup=np.searchsorted(idx[idx<=opp],np.minimum(idx,opp))
for tag in ['pure','mixed','weak']:
 d=np.load('../../round494/moving/'+tag+'.npz');a=d['A'];w=float(d['w'])
 q=(a[:,1]-1j*a[:,2])[:,lookup]
 b=q@q[0].conj()/np.linalg.norm(q[0])**2
 rr=np.arange(len(b))*.02
 width=np.sqrt(np.sum(abs(b)**2*rr**4)/np.sum(abs(b)**2*rr**2)/3)
 t0=2*m*width**2
 print(tag,'rms',width,'gaussian time',t0,'ratio',(1+(T/t0)**2)**(-.75))
 p=np.interp(np.hypot(r[:-2,None],z),rr,b,right=0.)
 K=V[0:1]
 kernel=np.cos(theta*(T/dt))+1j*w*dt*np.sin(theta*(T/dt))/np.sin(theta)
 for mode in ['rest','motion']:
  u=p*np.exp(-1j*w*z*(v if mode=='motion' else 0))
  start=fft(u,axis=1)
  b1=ifft((U[0]@((V@start)*kernel)))
  print(tag,mode,'peak ratio, v',abs(b1).max(),z[abs(b1).argmax()]/T,flush=True)
