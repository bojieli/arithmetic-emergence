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
    K=(sp.kron(Kr,sp.eye(25))+blockdiag(H)).tocsc()
    D=H+Kr.diagonal()[:,None,None]*I25
    neg=0
    for i,k in enumerate(Kr.diagonal(1)):
        neg+=int(np.sum(np.linalg.eigvalsh(D[i])<0))
        D[i+1]-=k*k*np.linalg.inv(D[i])
    neg+=int(np.sum(np.linalg.eigvalsh(D[-1])<0))
    q=b.summary(G,b.newton(G,Y,u,w=w))
    print('test',j,w,q['J'],q['bind'],'index',neg,flush=True)
    if neg:
        N=25*G.n
        A=sp.bmat([[None,sp.eye(N)],[-K,-2*w*sp.kron(sp.eye(G.n),J25)]],format='csc').astype(complex)
        for sig in [.015,.055]:
            vals,V=eigs(A,sigma=sig,k=4,tol=1e-10,v0=np.random.default_rng(42).normal(size=2*N))
            idx=vals.real.argmax();l=vals[idx];v=V[:,idx]
            print('shift',sig,l,'res',np.linalg.norm(A@v-l*v),flush=True)
for tg in ([w,.37,.30] if f==1 else [w]):
    while abs(tg-w)>1e-9:
        w+=np.clip(tg-w,-.003,.003)
        t=b.newton(G,Y,u,w=w)
        Y,u=t['Y'],t['u']
    for j in [1,2]:cross(Y,u,w,j)
