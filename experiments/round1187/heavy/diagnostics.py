import numpy as np,sys
sys.path.insert(0,'../../round1136/convergence')
from orders import rc,calc
d=np.load('compact/heavy-modes.npz')['nominal']
q=d[:,5]+1j*d[:,6]
p=d[:,7]+1j*d[:,8]
q1=d[:,0]+1j*d[:,1]
J=-np.imag(np.conj(q)*p)
J=J/J[0]
inc=-np.angle(q[1:]*q[:-1].conj())
amp=abs(q/q[0])
mix=abs(q1/q)
for f in [np.where(amp<.05)[0],np.where(inc<=0)[0],np.where(J<=0)[0]]:
 print('threshold count, first,last',len(f),f[0] if len(f) else None,f[-1] if len(f) else None)
print('late amp minimum, J minimum, phase step minimum, median |q1/q2|,max')
for lo in range(2000,8000,1000):
 w=slice(lo,lo+1000);print(lo,min(amp[w]),min(J[w]),min(inc[w]),np.median(mix[w]),max(mix[w]))
phase=-np.unwrap(np.angle(q));phase-=phase[0]
v=1/np.sqrt(5);rc.s=np.sqrt(1-v*v)
rest=calc('../../round1148/space/compact/rest',70.)
age=rc.inverse(rest,phase)
e=np.inf
for i in range(2000,8001-int(np.ceil(1000/rc.s))):
 j=np.arange(i+int(np.ceil(1000/rc.s)),8001)
 e=min(e,1e6*(min((age[j]-age[i])/(rc.s*(j-i)))-1))
print('minimum signed error ppm',e)
