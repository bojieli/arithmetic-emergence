import numpy as np
from measure import parts
from scipy.integrate import quad
def coulomb(R):
 def integrand(a):return 630*a**4*(1-a)**4/(R+40-80*a)
 return quad(integrand,0,1)[0]/(8*np.pi)
def score(label,m,e,h,r,Q,A):
 k=coulomb(r)
 q=(1-np.sqrt(1-4*k*m))/(2*k)
 print(label,r,'equiv radius',1/(8*np.pi*k),'actual shell %',100*h,'static total-charge estimate %',100*k*q*q/m,'using Q, Q+A, A',*[round(x,6) for x in 100*k*np.array([Q*Q,2*A*Q-Q*Q,A*A])/m])
for name in ('main','bare'):
 d=np.loadtxt('../../round682/charge/'+name+'.txt')
 p=parts(d)
 score(name,p[0],p[1],p[3],120,(1+p[5])*p[0],(1+p[6])*p[0])
for name in ['w4a','w2a','random']:
 d=np.loadtxt(name+'.dat',skiprows=1)
 for r in [80,120,160]:
    t,_,E,S,D,H,P,Q,J,A,U,L,low=d[d[:,1]==r].T
    m=lambda a:np.trapezoid(a,t)/10000
    score(name,m(E),m(S)/m(E)-1,-m(H)/m(E),r,m(Q),m(A))
