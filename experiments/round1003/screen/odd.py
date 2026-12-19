import numpy as np
from scipy.integrate import cumulative_trapezoid as cum
c=.712768189823743
k=np.load('chi.npy',mmap_mode='r')
n=len(k);h=.04
z=(np.arange(n)-n//2)*h+100
X=np.zeros(n);V=np.zeros(n)
for s in [-1,1]:
 for tau,w in [(240,1),(450,-2),(660,1)]:
    u=np.clip(.5+(s*z/c-tau)/120,0,1)
    X+=-.004*s*w*u**3*(10+u*(-15+6*u))
    V+=-.004*s*w*30/120*u*u*(1-u)**2
q=k.mean(1)
x=np.gradient(X)*q
v=np.gradient(V)*q
I=cum(v,z,initial=0.)
a,b=[np.fromfile(f"998{tag}.dat").reshape(-1,13,125)[:,5].mean(1) for tag in ['plus','minus']]
U,V=[np.fromfile(f"../../round996/neutral/998{tag}.dat").reshape(-1,13,125)[:,5].mean(1) for tag in ['plus','minus']]
delta=1e6*.5*(a-b-U+V)
for C in [c,.7186501259134437]:
    d=np.arange(961)*C
    m=.5*(np.interp(d,z,x)+np.interp(-d,z,x))+.5*(np.interp(d,z,I)-np.interp(-d,z,I))/C
    print('speed',C,'hChi average range',h*q.min(),h*q.max(),'total initial mean displacement and velocity',np.trapezoid(x,z),np.trapezoid(v,z))
    for name,y in [('predicted',1e6*m),('measured',delta)]:
        print(name,'age, rate',cum(y,initial=0)[880:].mean(),y[880:].mean())
    print('RMS curves and diff',np.sqrt(np.mean((1e6*m)**2)),np.sqrt(np.mean(delta*delta)),np.sqrt(np.mean((delta-1e6*m)**2)))
