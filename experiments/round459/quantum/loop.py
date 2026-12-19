from screen import *
from cell import *
import json
N=625
def spec(X):
    ans=[]
    for j in range(3):
        for k in range(3):
            nu=(2-2*np.cos(2*np.pi*k/5))/8
            H=hessj(X,j,0)+nu*((X**2)[:,:,None]*I25+T25@((X**2)[:,:,None]*I25)@T25)/2
            lam=np.linalg.eigvalsh(H)
            ans.extend([lam]*((1+(j!=0))*(1+(k!=0))))
    return np.concatenate(ans,axis=1)
def field(Y,u,phase=0):
    return Y[:,xx]+np.sqrt(2)*np.cos(4*np.pi*zz/5+phase)*u[:,xx]
def direct(X):
    # y,w,x,z order
    a=np.arange(N).reshape(5,5,5,5)
    P=np.eye(N)[np.roll(a,-1,axis=2).ravel()]
    Q=np.eye(N)[np.roll(a,-1,axis=1).ravel()]
    i,k,x,z=np.indices(a.shape)
    R=np.eye(N)[a[(i+1)%5,k,x,(z+x)%5].ravel()]
    A=P+Q+R
    M=(6*np.eye(N)-A-A.T)/8
    T=np.kron(np.eye(25),T25)
    x=np.tile(X,25)
    H=np.diag(M@(x*x))/2+x[:,None]*x[None,:]*M
    return np.linalg.eigvalsh((H+T@H@T)/2)
def log(a):
    return np.log(np.maximum(np.abs(a),1e-30))
lam=spec(np.ones((1,25)))
tr=(lam**2).sum()
scale2=np.exp((lam**2*log(lam)).sum()/tr-1)
B=tr/N/(64*np.pi**2)
def det(l,scale=1):
    return np.mean(l*l*(log(l/(scale**2*scale2))-1.5),axis=1)/(64*np.pi**2)
def loop(X):
    return det(spec(X))+B/2
def radial(X):
    s=np.mean(X**2,axis=1)
    return B*(s**2*(log(s)-.5)+.5)
def verify():
    print('vacuum',tr,scale2,B,np.sqrt(8*B),MU)
    assert abs(tr-13125/32)<1e-9
    rays=np.array([.2,.5,.9,1,1.1,1.2,1.6])[:,None]*np.ones((1,25))
    assert np.max(abs(loop(rays)-radial(rays)))<1e-14
    for h in [.01,.005,.0025,.00125]:
        Y=np.ones((1,5));u=vec[None,:]*h
        d=2*(loop(field(Y,u))-loop(Y[:,xx]))[0]/h**2
        print('gap h',h,'delta_m2',d,'m_static',np.sqrt(m*m+d))
def test(G,t,lbl,control=False):
    Y,u=t['Y'],t['u'];X=field(Y,u)
    L=spec(X)
    V=det(L)+B/2
    VX=radial(X)
    W=G.w
    imag=np.mean(np.minimum(L,0)**2,axis=1)/(64*np.pi)
    ct=np.mean(u**2,axis=1)**2
    tree=b.pot0(Y,u)[0]/5 if hasattr(b,'pot0') else pot0(Y,u)[0]/5
    if control:
        err=max(np.max(abs(np.sort(L[i])-direct(X[i]))) for i in [0,int(10/G.h)])
        ue=np.max(abs(np.sort(L[:10])-np.sort(spec(field(Y[:10],u[:10],.782)))))
        print('checks',lbl,'direct',err,'phase',ue)
        assert err<1e-11 and ue<1e-11
    sub=det(L,2)-det(lam,2)
    shift=-np.log(4)*((L*L).mean(axis=1)-tr/N)/(64*np.pi**2)
    assert np.max(abs(sub-V-shift))<1e-14
    result=dict(label=lbl,**b.summary(G,t),tree=W@tree,local=W@V,radial=W@VX,delta=W@(V-VX),imag=W@imag,
                cterm=W@ct*B,unmatched=W@shift,minlam=L.min(),maxneg=np.max((L < -1e-10).sum(1)).item())
    print(json.dumps(result),flush=True)
    if control:
        for r in (0,5,10,20):
            i=int(r/G.h)
            out=[G.r[i],tree[i],V[i],VX[i],imag[i],L[i].min(),(L[i]<-1e-10).sum()]
            for D in (np.ones(25),X[i]-Y[i,xx]):
                p=X[i]+np.array([1,-1])[:,None]*D*1e-5
                for fun in [loop,radial]:
                    a=fun(p);out.append((a[0]-a[1])/2e-5)
            print('point',lbl,*out)
if __name__=='__main__':
    R,h=map(float,sys.argv[1:]);G=b.Grid(3,R,h)
    configure(G,MU,'cw')
    p=np.load(f'cw-1.0-{R}-{h}.npz')
    T={k:p[k].item() if p[k].ndim==0 else p[k] for k in p.files}
    control=R==200 and h==.25
    if control:verify()
    for tg in [T['w'],.37,.33,.30]:
        while abs(tg-T['w'])>1e-10:
            T=b.newton(G,T['Y'],T['u'],w=T['w']+np.clip(tg-T['w'],-.003,.003))
        test(G,T,'edge' if tg>.38 else str(tg),control)
