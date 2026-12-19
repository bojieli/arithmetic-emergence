import numpy as np,math
n=64;K=256
a=np.loadtxt('typical.txt',skiprows=1)
print('TV bounds from independent pairs via chi squared')
for w,s in a[:,3:5]:
    chi=(128+3*n-1)*K*2*math.log1p(2*.96**(2*w)+.96**(2*s))
    print(w,s,.5*math.sqrt(math.expm1(chi)))
print('primary age bound',2*n*(128+n+(n-1)/2)*.96**512)
print('walk prefix bound',2*n*.5*math.sqrt(124)*.82**128)
print('average generic',a[:,8:].mean(axis=0))
# Exact elementary power bound for the walk. Since P is real symmetric
# and P-J normal, compare trace((P-J)^1024) to .82^1024.
from experiment import P
A=np.rint(P*4).astype('int64').astype(object)
for _ in range(10):A=A@A
print('trace certificate for |lambda| < .82')
assert int(A.trace()-4**1024)*100**1024 < (4*82)**1024
print('passed')
