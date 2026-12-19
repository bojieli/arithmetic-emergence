from hill import *
from scipy.optimize import minimize
def dense(k):
    G=np.eye(25,dtype=complex)*4
    for x in range(5):
        for y in range(5):
            for s in [-1,1]:
                i=5*x+y
                G[i,5*((x+s)%5)+y]-=1
                G[i,5*x+(y+s)%5]-=np.exp(2j*np.pi*k*x*s/5)
    return G/8
D=dense(0).real
B=dense(4)
lam,V=np.linalg.eigh(M(1,0))
mu=lam[0];m=np.sqrt(mu)
v=V[:,0]*np.sign(V[:,0].sum())
x,y=np.indices((5,5))
U=np.stack([(v[(x+3*j)%5]*np.exp(2j*np.pi*y*j/5)).ravel() for j in range(5)],axis=1)*np.sqrt(5/2)
assert np.linalg.norm(dense(2)@U-mu*U)<1e-12
G=D+2*mu*np.eye(25)
H=B/2+mu*np.eye(25)
K=.5*(D-G@np.linalg.pinv(D)@G)
L=.25*B-H@np.linalg.inv(B-4*mu*np.eye(25))@H
def E(c,rev=False):
    a=U@c
    b=abs(a)**2
    g=a**2
    return (b@K@b+g.conj()@(.25*B if rev else L)@g).real/25
def curv(c,q,rev=False):
    p=np.zeros(5,complex);p[q]=1/np.sqrt(2);p[-q]=1/np.sqrt(2)
    def d(p):
        return 2*((E(c+p,rev)+E(c-p,rev))/2-E(c,rev)-E(p,rev)-2*E(c,rev))
    return np.array([d(p),d(p*1j)])
def factors(w):
    r,x=load(w,.25,200,4,False)
    u2=(x[1]**2).mean(axis=1)*2
    return np.sum(r*r*u2*u2)/np.sum(r*r*u2)
if __name__=='__main__':
    c=np.eye(5,dtype=complex)[0]
    print('m gap, double harmonic smallest denominator',m,min(abs(np.linalg.eigvalsh(B)-4*mu)))
    for rev in [False,True]:
        print('rev',rev,'pure',E(c,rev))
        for j in [1,2]:
            a=curv(c,j,rev)
            print('j',j,'curvatures',a)
            if np.prod(a)<0:
                for w in [.394591845,.407,.4089,.412,.414]:
                    print(w,factors(w),factors(w)*np.sqrt(-np.prod(a))/(2*m))
        rng=np.random.default_rng(482)
        f=lambda x:E((x[:5]+1j*x[5:])/np.linalg.norm(x),rev)
        opt=[minimize(f,rng.normal(size=10),method='BFGS',tol=1e-10) for _ in range(25)]
        print('opt values',np.unique([round(u.fun,7) for u in opt]))
        for u in sorted(opt,key=lambda t:t.fun)[:3]:
            b=(u.x[:5]+1j*u.x[5:])/np.linalg.norm(u.x)
            print('opt',u.fun,'coeff',np.round(b*np.exp(-1j*np.angle(b[0])),5))
