import numpy as np
from scipy.special import j0
from scipy.optimize import linprog
p=np.linspace(0,.2,501)
r=np.arange(25)
D=j0(p[:,None]*r)
y=np.exp(-.5*(60*p)**2)
W=[]
for L in [1,3,10,100,1000,10000,100000,1000000]:
 B=np.c_[D,-D]
 A=np.r_[np.c_[B,-np.ones(len(y))],np.c_[-B,-np.ones(len(y))],np.r_[np.ones(50),0][None,:]]
 res=linprog(np.r_[np.zeros(50),1],A_ub=A,b_ub=np.r_[y,-y,L],A_eq=np.r_[B[0],0][None,:],b_eq=[1.])
 if res.success: W.append(res.x[:25]-res.x[25:50])
 else:print(L,res.message)
H=D[:,1:]-1
U,s,V=np.linalg.svd(H,full_matrices=False)
for i in range(15):
 z=V.T@((U.T@(y-1))*s/(s*s+10.**-i))
 W.append(np.r_[1-z.sum(),z])
W=np.array(W)
np.savetxt('weights.csv',W,delimiter=',')
print(np.c_[abs(W).sum(axis=1),abs(D@W.T-y[:,None]).max(axis=0)])
