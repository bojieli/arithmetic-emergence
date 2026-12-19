import numpy as np
from scipy.optimize import brentq
x,y,z=np.indices((5,5,5))
M=np.eye(125)*4
for a,b,c in np.ndindex(5,5,5):
    i=a*25+b*5+c
    for s in [-1,1]:
        M[i,(a+s)%5*25+b*5+c]-=1
        M[i,a*25+(b+s)%5*5+(c+s*a)%5]-=1
M/=8
mu=(5-np.sqrt(5))/16;m=np.sqrt(mu)
v=np.array([1.9021130325903068]+[.5877852522924738]*4)/np.sqrt(5)
U=np.stack([(v[(x+3*j*sign)%5]*np.exp(2j*np.pi*(y*j+sign*2*z)/5)).ravel() for sign in [1,-1] for j in range(5)],axis=1)*np.sqrt(5/2)
assert np.linalg.norm(M@U-mu*U)<1e-12
assert np.linalg.norm(U.conj().T@U/125-.5*np.eye(10))<1e-12
G=M+2*mu*np.eye(125)
H=M/2+mu*np.eye(125)
K=.5*(M-G@np.linalg.pinv(M)@G)
L=.25*M-H@np.linalg.inv(M-4*mu*np.eye(125))@H
def E(c):
    a=U@c
    b=abs(a)**2
    g=a**2
    return (b@K@b+g.conj()@L@g).real/125
# Real homogeneous degree-four polynomial coefficient of t² in E(c+tp)
def q(c,p):
    return (E(c+p)+E(c-p))*.5-E(c)-E(p)
e=np.eye(10,dtype=complex)
A=E(e[0]);B=E(e[5]);C=q(e[0],e[5])
def response(eta,j):
    a,b=np.array([1+eta,1-eta])/np.sqrt(2*(1+eta**2))
    c=a*e[0]+b*e[5]
    # dE / d|c_+|², dE/d|c_-|²
    l1=2*A*a*a+C*b*b;l2=2*B*b*b+C*a*a
    def curvature(p):
        return 2*(q(c,p)-l1*np.sum(abs(p[:5])**2)-l2*np.sum(abs(p[5:])**2))
    P=e[[j,5-j,5+j,10-j]]
    P=np.r_[P,P*1j]
    h=np.array([[(curvature(p+r)-curvature(p-r))/4 for p in P] for r in P])
    J=np.kron(np.array([[0.,1.],[-1.,0.]]),np.eye(4))
    return np.linalg.eigvalsh(h),np.linalg.eigvals(J@h/(2*m))
if __name__=='__main__':
    print('M−4mu gap',min(abs(np.linalg.eigvalsh(M)-4*mu)),'A B C',A,B,C)
    for eta in [0,.001,.1,.2,.3,.4,.5,.6,.7,.8,.9,1]:
        for j in [1,2]:
            h,r=response(eta,j)
            print(eta,j,'curvature',np.round(h[::2],6),'maxReal',round(max(r.real),6),'positive imaginary',np.round(np.sort(r.imag[r.imag>1e-5]),6))
