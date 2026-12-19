import numpy as np
from scipy.integrate import solve_bvp,simpson
from scipy.special import erf
import sys
def bound(B,amp=.005,L=20,tol=1.e-7):
    # x=sqrt(amp) r ; u=amp f ; s=amp g ; w²=1−amp a
    def fun(x,y,p):
        f,fp,g,gp=y
        return np.array([fp,(p[0]+np.expm1(2*amp*g)/amp)*np.exp(-2*B*amp*g)*f-2*amp*B*gp*fp,
                     gp,np.exp(2*amp*g)*f*f+B*amp*np.exp(2*B*amp*g)*fp*fp])
    def bc(l,r,p):return [l[0]-1,l[1],l[3],r[0],r[2]+r[3]*L]
    x=np.linspace(0,L,401)
    f=np.exp(-(x/2)**2)
    g=-np.sqrt(2*np.pi)*erf((x+1.e-10)/np.sqrt(2))/(2*x+2.e-10)
    y=np.array([f,-x*f/2,g,np.gradient(g,x)])
    s=solve_bvp(fun,bc,x,y,p=[1],S=np.diag([0,-2,0,-2]),tol=tol,max_nodes=40000)
    if not s.success:raise ValueError(s.message)
    x=np.linspace(0,L,10001)
    r=x/np.sqrt(amp)
    f,fp,g,gp=s.sol(x)
    u=amp*f
    up=amp**1.5*fp
    sig=amp*g
    sp=amp**1.5*gp
    w=np.sqrt(1-amp*s.p[0])
    def integ(q):
        return simpson(q*r*r,x=r)
    A=r[-1]**2*sp[-1]
    M=integ(np.exp(2*sig)*u*u)
    D=integ(np.exp(2*B*sig)*up*up)
    F=integ(sp*sp)+A*A/r[-1]
    K=integ(w*w*u*u)
    E=.5*(K+M+D+F)
    Q=K/w
    result=np.array([A,E,Q,w,sig[0],A/E,1-E/Q,(M+B*D)/A-1,(F-2*D)/E,np.min(f)])
    return result,s
if __name__=='__main__':
    print('beta amp L tol A E Q w s0 A/E 1-E/Q source_err virial min_f')
    for B in [0,1,2,3]:
        for amp,L,tol in [(.005,20,1e-6),(.005,32,1e-8),(.02,32,1e-8),(.001,32,1e-8)]:
            r,s=bound(B,amp,L,tol)
            print(B,amp,L,tol,*['%.10g'%v for v in r])
