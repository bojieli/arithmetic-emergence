import numpy as np
from pathlib import Path
import equilibrium as E
E.b=sorted(E.h1)[1]
s=Path('uniformdisc.py').read_text().split("s=Path('../../round594")[0].replace("label+'_uniform_5_500.npz'","'swap_'+label+'_1_5.npz'")
exec(s)
s=Path('signed.py').read_text().split('def search(job):')[1].split(' roots=[]')[0]
s=s[s.index(' def mass'):]
s=s.replace(' G=sp.kron',' T[0,0]+=0\n T=T+h*h/12*(T@T)\n G=sp.kron').replace('a=f*f-M','a=(2*np.sin(f*dt/2)/dt)**2-M').replace('diag=np.tile(-f*f,L)','diag=np.tile(-(2*np.sin(f*dt/2)/dt)**2,L)')
s=s.replace('  return 1/(u.conj()@x)','  if save:return x.reshape(L,d)\n  return 1/(u.conj()@x)')
exec('''def predict(p,b,guess,dt,h=1.,L=250):
 q=0;mode=1;N=5
 U,w,_,_,_,_,r=setup(dt,h=h,R=L*h)
 X=U/r[:,None,None];X[:,0]+=1
 A={j:v[:,0] for j,v in mixed.unpack(X).items()}
'''+s+'''
 u=np.zeros((L,d),complex);u[:,b+N]=r*A[1];u=u.ravel()
 save=False
 z=newton(fun,3e-6+1j*guess,x1=4e-6+1j*guess,tol=1e-12,maxiter=25)
 save=True
 x=fun(z);x/=x[0,b+N]/r[0]
 D=np.sinh((z-1j*jj*w)*dt)/dt
 den=2*np.sum(x*x*D)
 phase=np.exp(4j*np.pi*jj[:,None]*np.arange(5)/5)
 x0=np.real(U[:,0,0,None]+sum(r[:,None]*A[j][:,None]*phase[j+N] for j in jj if j))
 p0=np.real(sum(-1j*np.sin(w*j*dt)/dt*r[:,None]*A[j][:,None]*phase[j+N] for j in jj if j))
 a=np.fromfile(label+'_swap.bin').reshape(4,25,5,1601)[:2,0,:,np.round(r*4).astype(int)].transpose(1,0,2)*r[None,:,None]
 if not p:a-=np.stack([x0,p0])
 else:a*=0
 seed=np.random.default_rng(620).normal(size=(2,5,5,5))*np.array([1,.4])[:,None,None,None]
 seed=np.mean(seed*np.exp(-2j*np.pi*p*np.arange(5)/5)[None,:,None,None],axis=(1,2))[:,None,:]*np.exp(-r*r/288)[None,:,None]*r[None,:,None]
 for e in ([0,1e-7,1e-5,.001] if not p else [1e-7,1e-5]):
  f=a+e*seed
  if e==.001:
   f=a.copy()
   y=a[0]+x0
   F=.4*y@phase[1+N].real
   f[0]+=e*F[:,None]*phase[2+N].real
   f[1]+=e*.581688*F[:,None]*phase[2+N].imag
  dx,dp=f@phase.conj().T/5
  c=abs(np.sum(x*(D*dx+dp))/den)
  ratio=c/abs(A[1][0])
  print(label,p,b,dt,e,'w',w,'z',z,'line',w*b-z.imag,'abs',c,'ratio',ratio,'cross',np.log(.1/ratio)/z.real,flush=True)
''')
for label in ['mixed','weak']:
 for dt in [.1,.05]:
  for p,b,g in ([(0,2,.209095),(1,-2,-.453766)] if label=='mixed' else [(0,2,.208397),(1,-2,-.462499)]):predict(p,b,g,dt)
