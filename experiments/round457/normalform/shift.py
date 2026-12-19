from scipy.integrate import quad
import scipy.sparse as sp
import numpy as np
def period(s,h,E,w,J,Y,u,W0,r):
    Om=np.sqrt(E)
    g=abs(s)*np.sqrt(h*2*np.pi/(5*Om))/J
    delta=2*w-Om
    def inte(x):return (4*np.pi*h/5)*(x*r[:,None]**2).sum()
    a=u/np.sqrt(2*J)
    b=W0[:,0,None]*W[:,3][None,:]/r[:,None]/np.sqrt(8*np.pi*h*Om/5)
    assert abs(inte(2*w*a*a)-1)<1e-8 and abs(inte(2*Om*b*b)-1)<1e-8
    # x=Y+a sqrt(J) v+b sqrt(K) v² + cc, v=e^iθ. <V> from coefficients of X².
    def quartic(a,b):
        return inte(.5*(a*a+b*b)*((a*a+b*b)@B) + a*b*((a*b)@(C+D)) + .25*a*a*((a*a)@D)+.25*b*b*((b*b)@C))
    aa=quartic(a,0*b)
    bb=quartic(0*a,b)
    ab=quartic(a,b)-aa-bb
    alpha=4*aa-2*ab+bb
    # static variation in Y from disorder-averaged beat occupations
    def src(a,Mk):
        return Y*((a*a)@B)+2*a*((Y*a)@Mk)
    f=src(b,D)-2*src(a,C)
    V=Y[:,:,None]*B*Y[:,None,:]+u[:,:,None]*C*u[:,None,:]
    V[:,range(5),range(5)]+=(Y*Y+u*u)@B/2
    lap=sp.diags([-1.,2.,-1.],[-1,0,1],shape=(len(r),len(r)),format='csr')/h**2
    lap[-1,-1]-=1/h**2
    sol=sp.linalg.spsolve((sp.kron(lap,sp.eye(5))+blockdiag(V)).tocsc(),(r[:,None]*f).ravel()).reshape(len(r),5)/r[:,None]
    correction=-.5*inte(sol*f)
    print('w %.8f h %.3f quart %.7g neutral %.7g'%(w,h,alpha,correction))
    for c in [0.,alpha,alpha+correction]:
        coeff=np.array([-c*c,16*g*g+2*c*delta,-16*g*g*J-delta**2,4*g*g*J*J])
        k0=min(t.real for t in np.roots(coeff) if abs(t.imag)<1e-8 and t.real>0)
        den=np.polydiv(coeff,[-1,k0])[0]
        t=4*quad(lambda a: 1/np.sqrt(np.polyval(den,k0*np.sin(a)**2)),0,np.pi/2)[0]
        print(' T %.4f dQ %.5f'%(t,2.5*k0))
exec(open('freeze.py').read().split('        print(profile')[0] + """        period(s[0],h,e[0],d['w'], d['w']*4*pi*h*np.sum(u*u*r[:,None]**2)/5,Y,u,W0,r)""")
