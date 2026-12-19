import sys,numpy as np
sys.path.insert(0,'../../round718/mixing')
from cell import *
B=np.rint(20*np.sqrt(b[indices(G)])).astype(int)**2
V=B[0]
# Reindex each bond p g as g. Neighbors are s g and t g.
n=np.array([I[h] for h in steps.values()])
J=B[n,None,:]+B[n][None,:,:]-2*V
A=(B[1:]-V).reshape(-1,125)@J.reshape(-1,125).T
P=np.max(np.sum(abs(B-V),axis=1))
print('cases, count nonpositive, minimum, maximum byte products, maximum L1 integer',A.size,(A<=0).sum(),A.min(),A.max(),P)
print('min change leading coefficient',A.min()/125/400**2,'max L1 diff',P/125/400)
def bound(t):
 c=4*B.max()/400
 r=np.cosh(np.sqrt(c)*t)-1-c*t*t/2
 d=t*t*(B.max()-B.min())/400
 return A.min()/125/400**2*t*t-P/125/400*(2*r+(r+d)**2)
for t in [.25,.28,.30,.35,.4,.45,.5]:print(t,bound(t))
from fractions import Fraction as Fr
t=Fr(1,4);q=Fr(4*int(B.max()),400)*t*t
R=q**2/24/(1-q/30)
d=t*t*Fr(int(B.max()-B.min()),400)
gap=Fr(int(A.min()),125*400**2)*t*t-Fr(int(P),125*400)*(2*R+(R+d)**2)
assert gap>Fr(4,1000)
print('rigorous change bound at t=1/4',float(gap),gap)
