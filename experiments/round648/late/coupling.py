import numpy as np
x=np.load('s0_1_180_4_0.394613.npz')
y=np.load('s0_1_180_2_0.406088.npz')
a=np.load('odd0.39459.npz');b=np.load('odd0.406.npz')
L=180;r=x['r']
q=np.array([z['x'][:,len(z['x'][0])//2,:].mean(1) for z in [x,y]])
q=q/q[:,:1];q=q.real/np.linalg.norm(q,axis=1)[:,None]
odd=[d['x'][:,4,:]/r[:,None] for d in [a,b]]
freq=np.array([z['z'].imag for z in [x,y]])
om=np.array([z['z'].imag for z in [a,b]])
print('freq',freq,om,'detuning',freq-om)
C=np.zeros((2,2),complex)
for i in range(2):
 for j in range(2):
  v=odd[i]*odd[j]
  H=2*(2-2*np.cos(2*np.pi/5))/8*v.mean(1)
  C[i,j]=np.sum(q[i]*q[j]*H)*(1+(i!=j))/(2*np.sqrt(freq[i]*freq[j]))
print('direct projected rates per unit amplitude²',abs(C))
f=np.loadtxt('oddmeasure.txt')
for i in range(0,len(f),10):
 t,u,A,v,B=f[i]
 g=C*np.outer([A,B],[A,B])
 print('time',int(t),'g11 g12 g22',*np.round(1e6*abs(g[np.triu_indices(2)]),4))
for e in (1,1e-5,1e-3):
 seed=np.random.default_rng(640).normal(size=(2,5,125,1));seed-=seed.mean(1,keepdims=True)
 U=seed*np.array([1,.4])[:,None,None,None]*r*np.exp(-r*r/288)
 U=np.fft.fft(U,axis=1)/5
 full=np.sum((abs(U[0])**2+6.25*abs(U[1])**2))/125
 for k in [1,2]:
  B=U[:,k].mean(1)
  coeff=B@q.T
  if e==1:print('seed fraction k',k,(np.sum(abs(U[0,k])**2+6.25*abs(U[1,k])**2)*2/125/full),'q12',2*(abs(coeff[0])**2+6.25*abs(coeff[1])**2)/full)
