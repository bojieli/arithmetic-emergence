import numpy as np,sys
sys.path.insert(0,'../../round466/native')
import balance as b
from scipy.interpolate import CubicSpline
orig=b.operator
speed=1.
def operator(r,h,w,N,YR):
 # common solve at spacing h/c, restore scalar stiffness on DC mean
 H=orig(r,h/speed,w,N,YR)
 L=len(r)
 B=b.sp.diags([-1.,2.,-1.],[-1,0,1],shape=(L,L),format='csr')/h**2
 B[0,0]+=1/h**2
 B[-1,-1]-=1/h**2
 P=np.zeros((10*N,10*N));P[:5,:5]=.2
 return H+(1-speed**2)*b.sp.kron(B,P)
b.operator=operator
for tag,w in [('A',.394591845),('B',.407)]:
 d=np.load('../../round466/native/fine_%s_4.npz'%w)
 r=d['r'];X=d['X'];N=4
 for speed in [.9,1.,1.1]:
    Z=b.solve(r,.25,w,N,X.copy())
    if Z is None:raise ValueError('convergence')
    np.savez_compressed(f'{tag}{speed}.npz',X=Z,r=r,w=w)
# Continuation to detect and avoid branch jumps
tag='A'; w=.394591845
D=np.load('A1.0.npz');X=D['X'];r=D['r']
for speed in [.98,.96,.94,.92,.9]:
 X=b.solve(r,.25,w,N,X)
 if X is None:break
 np.savez_compressed(f'{tag}c{speed}.npz',X=X,r=r,w=w)
