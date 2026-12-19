from experiment import *
R=1/c.b[P]
sig=np.linalg.svd(R,compute_uv=False)[-1]
u=R.mean()
x=np.cumsum(1/b/u-1,axis=0)
x-=x.mean(0)
energy=np.mean(x*G(x))
gap=2*sig**2/(L**2*N*R.max()*u**2)
print('compliance min singular, mean, graph energy at smooth corrector, Jensen floor, sufficient h below',sig,u,energy,gap,np.sqrt(gap/energy))
# Integrated estimate of variation, no occupation granularity assumption
for h in [.002,.01,.02,.04,.08]:
 k=solve(b,h)[0]
 print('h,upper rms axial speed departure from c* for every K<=tour',h,np.sqrt(k-1/u))
from fractions import Fraction as F
from math import lcm
# Exact certificate of sigma_min(R)>1.45 from scaled leading minors
a=np.rint(20*np.sqrt(c.b)).astype(int)
D=lcm(*[int(v)**2 for v in a])
R0=np.array([400*D//int(v)**2 for v in a],dtype=object)[P]
Q=(R0.T@R0)*400-np.eye(N,dtype=object)*(29*D)**2
old=1
for j in range(N):
 ref=Q[j,j]
 assert ref>0
 if j+1<N:
  tail=Q[j+1:,j+1:]
  tmp=ref*tail-Q[j+1:,j,None]*Q[j,None,j+1:]
  tail[:]=tmp//old
 old=ref
mean=F(sum(R0[0]),D*N)
rmax=F(max(R0[0]),D)
R1=R0[c.H[:,0]]
x=np.cumsum(N*R1-sum(R0[0]),0)
x=x*L-x.sum(0)
e=sum(sum((x-x[:,j])**2 for j in ids[:,[1,3]].T).ravel())
p=F(e,8*N*L*(L*sum(R0[0]))**2)
g=2*F(29,20)**2/(L**2*N*rmax*mean**2)
assert abs(float(p)-energy)<1e-12
assert g>F(18,100000)**2*p
print('exact minors all positive, Jensen floor and energy',float(g),float(p))
