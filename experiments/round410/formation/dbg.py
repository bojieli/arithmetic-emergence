import sys; sys.argv=['form.py','--N','256','--pin','1','--ic','ball:sol1.0.npz','--T','0']
import numpy as np, cupy as cp, form
X,P=form.make_ic()
O=form.diag(X,P)
N=form.N; dx=form.dx
g=(cp.arange(N)-N//2)*dx
r=cp.sqrt(g[:,None,None]**2+g[None,:,None]**2+g[None,None,:]**2)
e=O[0]; n=O[1]+O[2]
for R in (10,15,25,40,60,100,200):
    sel=r<R
    print(R, float(e[sel].sum())*dx**3, float(n[sel].sum())*dx**3)
print('total', float(e.sum())*dx**3)
# energy components
Xc=X.reshape(25,N,N,N)
print('E at centre',float(e[N//2,N//2,N//2]), 'n', float(n[N//2,N//2,N//2]))
