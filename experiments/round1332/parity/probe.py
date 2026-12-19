import sys,numpy as np
sys.path.insert(0,'../../round1315/orientation')
from geometry import M,P,C,X,Y,x,y,z,m1
O=np.stack([C[:,1]-C[:,4],C[:,2]-C[:,3]],axis=1)/np.sqrt(2)
def poly(q):
 u=M@(q*q)
 return np.mean(q*u*(m1**2*q*q+u/2))
