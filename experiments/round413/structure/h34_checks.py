# H3/H4 numerical checks. Nothing here simulates the lattice; each block verifies an algebraic or quadrature claim of report.md.
import numpy as np
rng=np.random.default_rng(34)
eta=np.diag([-1.,1,1,1])
def low(T):return eta@T@eta
dot=lambda T,S:np.sum(T*low(S))
tr=lambda T:np.trace(T@eta)
# (a) R379 one-parameter family = massless scalar-tensor exchange, d = 2/(1+alpha^2) = 1+gamma
worst=0
for _ in range(1000):
    A=rng.normal(size=(4,4));B=rng.normal(size=(4,4));T=A+A.T;S=B+B.T
    a2=rng.uniform(0,5)
    Kten=2*dot(T,S)-tr(T)*tr(S)        # massless helicity-2 exchange, rest-rest normalized to 1
    Ksc=tr(T)*tr(S)                    # trace-coupled scalar, rest-rest normalized to 1
    mix=(Kten+a2*Ksc)/(1+a2)
    d=2/(1+a2)
    worst=max(worst,abs(mix-(d*dot(T,S)+(1-d)*tr(T)*tr(S))))
print('(a) max |tensor+alpha^2 scalar mix - R379 form with d=2/(1+alpha^2)|:',worst)
def beam(th):
    k=np.array([1,np.cos(th),np.sin(th),0]);return np.outer(k,k)
rest=np.zeros((4,4));rest[0,0]=1
for a2 in (0,1/3,1,1e9):
    d=2/(1+a2);K=lambda T,S:d*dot(T,S)+(1-d)*tr(T)*tr(S)
    print('   alpha^2=%-8.3g d=%.4f gamma=%.4f  K(rest,rest)=%.3f K(rest,beam)=%.4f K(beam,antiparallel beam)=%.4f breathing weight 1-d/2=%.4f'%(a2,d,d-1,K(rest,rest),K(rest,beam(0)),K(beam(0),beam(np.pi)),1-d/2))
# (b) linearized Einstein gravity in D spacetime dimensions, static dust smeared over the extra dimensions:
#     h_MN proportional to T_MN - eta_MN T/(D-2); gamma = h_ii/h_00
for D in (4,5,6,11):
    T=-1.0  # trace of dust with T_00 = 1
    h00=1-(-1)*T/(D-2); hii=0-(1)*T/(D-2)
    print('(b) D=%d: gamma = h_ii/h_00 = %.6f  (1/(D-3) = %.6f) ; light bending / GR = (1+gamma)/2 = %.4f'%(D,hii/h00,1/(D-3),(1+hii/h00)/2))
# (c) eikonal deflection and Shapiro delay for the scalar-tensor family, direct ray integration
#     isotropic metric  -(1+2Phi)dt^2 + (1-2Psi)dx^2 ; tensor: Phi=Psi=-Gt M/r ; conformal scalar: Phi=-Gs M/r, Psi=+Gs M/r
def ray(Gt,Gs,M=1e-3,b=1.,X=2000.,nstep=400000):
    # refractive index n = 1 - Phi - Psi (first order);  d^2y/dx^2 = d n/dy  (small angle), delay = int (n-1) dx
    xs=np.linspace(-X,X,nstep+1);dx=xs[1]-xs[0]
    y=b;vy=0.;delay=0.
    for x in xs[:-1]:
        def acc(y,x):
            r=np.hypot(x,y);return -(2*Gt*M)*y/r**3      # grad_y of n-1 = 2 Gt M / r  (scalar part cancels)
        k1=acc(y,x);y2=y+vy*dx/2;k2=acc(y2,x+dx/2)
        delay+=2*Gt*M/np.hypot(x+dx/2,y2)*dx
        y+=vy*dx+k2*dx*dx/2;vy+=k2*dx
    return -vy,delay
for a2 in (0,1/3,1,50.):
    Gtot=1.;Gt=Gtot/(1+a2);Gs=Gtot-Gt
    M=1e-3;b=1.;X=2000.
    defl,delay=ray(Gt,Gs,M,b,X)
    gam=(1-a2)/(1+a2)
    print('(c) alpha^2=%-6.3g  deflection/(4 Gtot M/b) = %.5f  predicted (1+gamma)/2 = %.5f ; delay/(2 Gtot M ln(4X^2/b^2)) = %.5f  predicted %.5f'%(a2,defl/(4*Gtot*M/b),(1+gam)/2,delay/(2*Gtot*M*np.log(4*X*X/b/b)),(1+gam)/2))
# (d) conformal identity R[rho^2 eta] = -6 rho^-3 box rho, numerical Ricci scalar by finite differences
def rho(x):return 1.3+.2*np.sin(.7*x[0]+.3*x[1])+.1*np.cos(.5*x[2]-.4*x[3]+.2*x[0])+.05*x[1]*x[3]
def metric(x):return rho(x)**2*eta
def ricci_scalar(metric,x,h=2e-3):
    def dg(x):
        out=np.zeros((4,4,4))
        for c in range(4):
            e=np.zeros(4);e[c]=h
            out[c]=(-metric(x+2*e)+8*metric(x+e)-8*metric(x-e)+metric(x-2*e))/(12*h)
        return out
    def Gam(x):
        g=metric(x);gi=np.linalg.inv(g);d=dg(x)
        G=np.zeros((4,4,4))
        for a in range(4):
            for b in range(4):
                for c in range(4):
                    G[a,b,c]=sum(gi[a,e]*(d[b,e,c]+d[c,e,b]-d[e,b,c]) for e in range(4))/2
        return G
    G=Gam(x);dG=np.zeros((4,4,4,4))
    for c in range(4):
        e=np.zeros(4);e[c]=h
        dG[c]=(-Gam(x+2*e)+8*Gam(x+e)-8*Gam(x-e)+Gam(x-2*e))/(12*h)
    Ric=np.zeros((4,4))
    for b in range(4):
        for c in range(4):
            Ric[b,c]=sum(dG[a,a,b,c]-dG[c,a,b,a] for a in range(4))+sum(G[a,a,e]*G[e,b,c]-G[a,c,e]*G[e,b,a] for a in range(4) for e in range(4))
    return np.sum(np.linalg.inv(metric(x))*Ric)
x0=np.array([.3,-.2,.5,.1]);h=1e-2
box=sum(eta[c,c]*(-rho(x0+2*np.eye(4)[c]*h)+16*rho(x0+np.eye(4)[c]*h)-30*rho(x0)+16*rho(x0-np.eye(4)[c]*h)-rho(x0-2*np.eye(4)[c]*h))/(12*h*h) for c in range(4))
R=ricci_scalar(metric,x0)
print('(d) R[rho^2 eta] = %.8f ; -6 rho^-3 box rho = %.8f'%(R,-6*box/rho(x0)**3))
# (e) probe Hamiltonian of the recommended model: site multipliers (1+4 Phi) on P^2 and (1-2 Phi) on the M term, G untouched.
#     uniform Phi: rest frequencies scale as 1+Phi, long-wave speed as 1+2 Phi (to first order)
n=5
for Phi in (-1e-3,-1e-2):
    H=np.zeros((n,n))
    for xx in range(n):
        H[xx,xx]=4-2*np.cos(2*np.pi*2*xx/n);H[xx,(xx+1)%n]-=1;H[xx,(xx-1)%n]-=1
    m=np.sqrt(np.linalg.eigvalsh(H)[0]/8)
    w=np.sqrt((1+4*Phi)*(1-2*Phi))*m
    print('(e) Phi=%g: clock ratio omega/m = %.8f (1+Phi = %.8f) ; light speed sqrt(1+4Phi) = %.8f (1+2Phi = %.8f)'%(Phi,w/m,1+Phi,np.sqrt(1+4*Phi),1+2*Phi))
