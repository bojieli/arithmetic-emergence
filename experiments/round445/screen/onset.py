from screen import *
from cell import *
from scipy.sparse.linalg import eigs
mode=sys.argv[1]
f,R,h=map(float,sys.argv[2:])
G=b.Grid(3,R,h)
configure(G,f*MU,mode)
p=np.load(f'{mode}-{f}-{R}-{h}.npz')
Y,u,w=p['Y'],p['u'],float(p['w'])
def cross(Y,u,w,j):
    X=Y[:,xx]+np.sqrt(2)*np.cos(4*np.pi*zz/5)[None]*u[:,xx]
    s=np.mean(X**2,axis=1)
    g=(f*MU)**2*(s*np.log(s)/2 if mode=='cw' else 1-s**(-.5))
    H=hessj(X,j,w)+I25*g[:,None,None]
    E=sp.diags(1/np.sqrt(G.w))
    Kr=E@G.Ku@E

    D=H+Kr.diagonal()[:,None,None]*I25
    neg=0
    for i,k in enumerate(Kr.diagonal(1)):
        neg+=int(np.sum(np.linalg.eigvalsh(D[i])<0))
        D[i+1]-=k*k*np.linalg.inv(D[i])
    neg+=int(np.sum(np.linalg.eigvalsh(D[-1])<0))
    q=b.summary(G,b.newton(G,Y,u,w=w))
    print('test',j,w,q['J'],q['bind'],'index',neg,flush=True)
    return neg
def step(t,omega):
    return b.newton(G,t['Y'],t['u'],w=omega)
def index(t,j=1):
    return cross(t['Y'],t['u'],float(t['w']),j)
from scipy.optimize import newton
def solve(t,f1):
    global f
    f=f1
    configure(G,f*MU,mode)
    def deriv(t):
        v=np.hstack([np.zeros_like(t['Y']),G.w[:,None]*t['u']]).ravel()
        w=t['w']
        return t['J']/w+4*w*w/5*(v@b.splu(b.sparse_hessian(G,t['Y'],t['u'],w)).solve(v))
    w=float(t['w'])
    for _ in range(12):
        r=b.newton(G,t['Y'],t['u'],w=w,maxit=20)
        assert r and r['J']>30
        d=(r['E']-b.m*r['J'])/((w-b.m)*deriv(r))
        if abs(d)<1e-11:return r
        w-=d;t=r
    raise RuntimeError('not converged')
t=p
for f1 in np.arange(.99,.49,-.01):
    c=solve(t,f1)
    print('massfactor',f1)
    if index(c)==0:break
    t=c
lo,hi=f1,f1+.01
assert lo>.49
for _ in range(10):
    mid=(lo+hi)/2
    a=solve(c,mid)
    if index(a)==0:c=a;lo=mid
    else:t=a;hi=mid
for factor,sol in [(lo,c),(hi,t)]:
    print('critical',factor,b.fmt(b.summary(G,sol)))
