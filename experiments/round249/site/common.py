from math import log,pi,cos
from itertools import product
D=(2,3,4)
R=(1,2,3,4,6,12)
W=(14,16,20,24,28,30)
out=(18,26)
cases=list(product(D,R,W,(0,1)))
omitted=list(product(D,R,out,(0,1)))
K=.20890894205034952
k=K/64
J=1+K-k
b0=1+.04*(.2*log(84.79318771573914)-.8)
g=[1,b0,b0,1]
def line(x):return 2*(k*(1-cos(x))+J*(1-cos(5*x)))
