import numpy as np,sys
from pathlib import Path
sys.path.insert(0,'../../round600/abelian')
from bands import make,graph
M,C=make(1)
with open('../../round1091/memory/inputs.bin','rb') as f:
 idx=np.fromfile(f,'i',625).reshape(125,5)
 wt=np.fromfile(f,'d',5)
 A,m=np.fromfile(f,'d',2)
 y=np.fromfile(f,'d',750).reshape(6,125)
H=np.zeros_like(M);H[np.arange(125)[:,None],idx]=wt
assert np.array_equal(M,H)
x,b,z,_=graph(1)[0].T
P=np.kron(np.eye(25),np.full((5,5),.2))
G=np.eye(125)[(2*x%5)*25+(2*b%5)*5+z]
shift=np.eye(125)[x*25+b*5+(z+1)%5]
R=P.copy();B=P.copy()
rng=np.random.default_rng(1098)
for t in [1,2]:
 E=np.eye(25)[x*5+b]*np.exp(2j*np.pi*z[:,None]*t/5)/np.sqrt(5)
 q,rr=np.linalg.qr(rng.normal(size=(25,25))+1j*rng.normal(size=(25,25)))
 R+=2*(E@q@E.conj().T).real
 for j in range(5):
  D=np.eye(5)[x]*np.exp(2j*np.pi*(z[:,None]*t+j*b[:,None])/5)/5
  block=D.conj().T@M@D
  assert abs(block.imag).max()<1e-12
  a,F=np.linalg.eigh(block.real)
  for l in range(5):
   v=D@F[:,l]*np.sign(F[0,l] if l==0 else F[abs(F[:,l]).argmax(),l])
   if l==0:assert np.all(F[:,l]*np.sign(F[0,l])>0)
   w=np.exp(2j*np.pi*(z*t+j*b+(l*t%5)*x)/5)/np.sqrt(125)
   B+=2*np.outer(w,v.conj()).real
models={'native':np.eye(125),'dilation':np.eye(125)-P+P@G,'abelian':B,'generic':R}
print('model ortho kernel shift spectrum maxPositiveOffdiag J0 LinE QuadraticCubicQuarticPotential EDevianceRelative nonlinearMismatch')
def J(u,v):
 q,p=np.fft.fft(np.array([u,v]).reshape(2,25,5),axis=-1)[:,:,2]/5
 return -4*(q.conj()*p).imag.mean()/m
def force(K,u):return .5*(1+u)*(K@(u*(2+u)))
for name,Q in models.items():
 K=Q@M@Q.T
 checks=[abs(Q@Q.T-np.eye(125)).max(),abs(K.sum(0)).max(),abs(Q@shift-shift@Q).max(),abs(np.linalg.eigvalsh(K)-np.linalg.eigvalsh(M)).max()]
 assert max(checks)<1e-12
 if name=='abelian':
  assert abs(K-C).max()<1e-12
  K=C
 if name in ('native','dilation'):K=np.round(200*K)/200
 F=y@Q.T
 u0=A*(y[0]+y[4]); v0=A*m*(y[1]+y[5])
 u=Q@u0;v=Q@v0
 assert abs(J(u0,v0)-J(u,v))<1e-15
 assert abs((u@K@u+v@v)-(u0@M@u0+v0@v0))<1e-15
 a=u*(2+u);a0=u0*(2+u0)
 print(name,*checks,np.max(K-np.diag(np.diag(K))),J(u,v),(u@K@u+v@v)/250,u@K@u/250,u@K@(u*u)/250,((u*u)@K@(u*u))/1000,(a@K@a+4*v@v)/(a0@M@a0+4*v0@v0)-1,np.linalg.norm(force(K,u)-Q@force(M,u0)))
 with open(name+'.bin','wb') as f:
  for q in [K,np.array([A,m]),F]:q.tofile(f)
plan=[]
for d,W,kind,h,dt,L in [(d,70,'peak',1,.1,1600) for d in range(2,6)]+[(3,50,'narrow',1,.1,1600),(4,70*np.sqrt(.75),'rms',1,.1,1600),(3,70,'random',1,.1,1600),(3,70,'fine',.5,.05,3200),(4,70*np.sqrt(.75),'rmsfine',.5,.05,3200)]:
 for b in [1,-1]:
  plan.append(f'{kind} {d} {b} {h} {dt} {L} {W:.14g} {A:.14g}')
Path('plan').write_text('\n'.join(plan)+'\n')
