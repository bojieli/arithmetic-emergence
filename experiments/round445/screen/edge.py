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
a=p
while True:
    t=step(a,float(a['w'])-.004)
    assert t['w']>.25
    index(t,2)
    if not index(t):break
    a=t
for _ in range(14):
    c=step(a,.5*(t['w']+a['w']))
    if index(c):a=c
    else:t=c
for sol in (t,a):
    print('edge',b.fmt(b.summary(G,sol)),inertia(G,sol))
