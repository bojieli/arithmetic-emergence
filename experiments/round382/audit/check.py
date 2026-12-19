import numpy as np
from itertools import product
I=np.eye(3,dtype=np.int64)
P=-I[[0,2,1]]
Q=-I[[1,0,2]]
def U(a):return I+a*np.outer(I[0],I[2])
def mult(X,Y):return (P@X@P)@(Q@Y@Q)@(P@(2*I-X)@P)@(Q@(2*I-Y)@Q)
for a,b in product(range(-32,33),repeat=2):
 assert np.array_equal(U(a)@U(b),U(a+b))
 assert np.array_equal(mult(U(a),U(b)),U(a*b))
for a,b,c,d in product(range(-4,5),repeat=4):
 assert np.array_equal(mult(mult(U(a),U(b)),mult(U(c),U(d))),U(a*b*c*d))
print('SL3 integer pairs 4225 and nested products 6561 passed')
# Opposite null directions in 3+1. Degree 2 per alternating factor.
g=np.diag([-1,1,1,1]);e=np.eye(4,dtype=np.int64)
def B(i):
 u=e[0]+(-1)**i*e[3]; w=e[1+i%2]
 return (np.outer(u,w)-np.outer(w,u))@g
H=e
for i in range(8):
 A=B(i)
 assert np.array_equal(g@A,-A.T@g)
 assert not np.any(A@A@A)
 H=H@A@A
 assert np.any(H)
 print('factors',i+1,'degree',2*(i+1),'max abs leading entry before division',np.max(abs(H)))
