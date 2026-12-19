import base as b
from base import np,sp
import sys
MU=.2536*np.sqrt(.1291940014)
pot0,hess0=b.pot,b.hess
def configure(G,mu,mode):
    def correction(Y,u):
        s=np.mean(Y**2+u**2,axis=1)
        if mode=='cw':
            W=mu**2/8*(s*s*(np.log(s)-.5)+.5)
            g=mu**2/2*s*np.log(s)
            H=mu**2*(np.log(s)+1)
        else:
            W=mu**2/2*(np.sqrt(s)-1)**2
            g=mu**2*(1-s**(-.5))
            H=mu**2*s**(-1.5)
        return W,g[:,None],H
    def pot(Y,u):
        W,g,_=correction(Y,u)
        V,F,P,extra=pot0(Y,u)
        return V+5*W,F+g*Y,P+g*u,extra
    def hess(Y,u):
        _,g,H=correction(Y,u)
        X=np.hstack((Y,u))
        return hess0(Y,u)+g[:,:,None]*np.eye(10)+H[:,None,None]*X[:,:,None]*X[:,None,:]/5
    b.pot=pot;b.hess=hess
    G.KY[-1,-1]=G.A[-2]/G.h+G.betaY*(1+mu*G.r[-1])
def inertia(G,s):
    Y,u,w=s['Y'],s['u'],s['w']
    n=G.n
    A=b.hess(Y,u)*G.w[:,None,None]
    A[:,np.arange(5,10),np.arange(5,10)]-=w*w*G.w[:,None]
    A[:,np.arange(10),np.arange(10)]+=np.repeat(np.column_stack((G.KY.diagonal(),G.Ku.diagonal())),5,axis=1)
    nneg=0;I=np.eye(10);v=np.hstack([np.zeros_like(Y),G.w[:,None]*u])
    ell=-np.sum(G.w[:,None]*u*u)/(4*w*w)
    for i in range(n):
        nneg+=int(np.sum(np.linalg.eigvalsh(A[i])<0))
        inv=np.linalg.inv(A[i]);q=inv@v[i];ell-=v[i]@q
        if i<n-1:
            k=G.A[i+1]/G.h
            A[i+1]-=k*k*inv
            v[i+1]+=k*q
    return nneg,nneg-int(ell>0)
def run(mode,f,R,h):
    G=b.Grid(3,R,h)
    configure(G,0,mode)
    Y,u=b.guess(G,112.47,5)
    t=b.newton(G,Y.clip(.05),u,J=112.47)
    assert t is not None
    def step(t,w):
        return b.newton(G,t['Y'],t['u'],w=w,maxit=30)
    for w in [.29,.295,.3]:t=step(t,w)
    for mu in np.linspace(0,f*MU,41)[1:] if f else []:
        configure(G,mu,mode)
        t=step(t,.30)
        if t is None:print('FAIL mass',mu,flush=True);return
    def log(t):
        q=b.summary(G,t)
        if q['rms']>.32*R or q['umax']<.0001:return False
        if round(t['w']*10000)%100==0 or abs(q['bind'])<.0003:q['index'],q['fixedJ']=inertia(G,t)
        print(b.fmt(q),flush=True)
        return True
    log(t)
    for sg in (1,-1):
        w=.30;dw=.0025*sg;cur=t;prev=None
        while .11<w+dw<b.m-1e-5 and abs(dw)>1e-6:
            p=cur if prev is None else {k:cur[k]+dw/(w-prev['w'])*(cur[k]-prev[k]) for k in ['Y','u']}
            s=step(p,w+dw)
            if s is None or np.abs(s['u']-cur['u']).max()>.25*np.abs(cur['u']).max()+1e-4:
                dw/=2;continue
            if not log(s):break
            prev=cur;cur=s;w+=dw
            if sg>0:dw=min(dw*1.5,.0025,.15*(b.m-w))
if __name__=='__main__':
    run(sys.argv[1],*map(float,sys.argv[2:]))
