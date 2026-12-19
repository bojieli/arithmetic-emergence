import numpy as np
from scipy.integrate import solve_ivp
P=49;B=.95;R=.5;T=2*np.pi/R;A=.05
D=(np.roll(np.eye(5),-1,axis=0)-np.eye(5))/np.sqrt(8)
M=D.T@D
f=np.array([1,-.25,-.25,-.25,-.25])*A
b=np.linalg.lstsq(D.T,f,rcond=None)[0]
def block(j,a):
 d=2*np.sin(np.pi*j/P)
 def rhs(t,z):
    return np.r_[z[2:],-d*d*(B+a*np.cos(R*t))*z[:2]]
 m=solve_ivp(rhs,[0,T],[1.,0.,0.,1.],method='DOP853',atol=1e-13,rtol=1e-12).y[:,-1].reshape(2,2)
 return m
def test():
 table=[]
 for j in range(1,P//2+1):
    for a in [A,-.25*A]:
        m=block(j,a)
        table.append((np.max(abs(np.linalg.eigvals(m))),j,a,np.trace(m)))
 print('max multiplier, j, amplitude, trace')
 for row in sorted(table,reverse=True)[:4]:print(*row)
 assert max(table)[1:3]==(2,A)
 assert max(table)[0]>1.03 and max(table)[3]<-2
if __name__=='__main__':test()
