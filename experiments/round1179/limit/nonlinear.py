import numpy as np
from scipy.integrate import solve_ivp

h=.4; B=.95; T=3; n=4; l=5
G=np.diff(np.eye(n+2),axis=0)[:,1:-1]/h
bc=np.zeros((n+1,1));bc[0]=-(1-(n+1)*h*.25)/h;bc[-1]=(1+(n+1)*h*.25)/h
R=np.roll(np.eye(l),-1,axis=0)
M=(2*np.eye(l)-R-R.T)/8
P=np.eye(l)-np.ones((l,l))/l
mi=np.linalg.pinv(M,hermitian=True)
s,V=np.linalg.eigh(M);s=np.sqrt(np.maximum(0,s));s[0]=0
rng=np.random.default_rng(1179)
rand=lambda a:rng.normal(size=(a,l))
x0=1+np.arange(-1.5,2)*h*.5
x0=x0[:,None]+.015*rand(n)
v0=.03*rand(n);tx=.05*rand(n);tv=.05*rand(n)
a,b=rand(n+1)@P,rand(n+1)@P
norm=np.sqrt((a*a+b*b).sum(1,keepdims=True))
a*=.18/norm;b*=.18/norm
w0=(b@V*s)@V.T
g0=G@x0+bc
q0=B-.5*(g0*g0)@P+a
tq0=-(g0*(G@tx))@P
tw0=np.zeros_like(w0)
def join(*z):return np.concatenate([x.ravel() for x in z])
def unpack(y):
 yield from y[:4*n*l].reshape(4,n,l)
 yield from y[4*n*l:].reshape(-1,n+1,l)
def rhs(t,y,om):
 x,v,dx,dv,*m=unpack(y)
 g=G@x+bc;dg=G@dx
 if om:
    q,w,dq,dw=m
    f=[om*w,-om*(q+.5*g*g)@M,om*dw,-om*(dq+g*dg)@M]
 else:
    q=B-.5*(g*g)@P;dq=-(g*dg)@P;f=[]
 ax=-.5*x*(x*x@M)-G.T@(q*g)
 da=-.5*dx*(x*x@M)-x*((x*dx)@M)-G.T@(dq*g+q*dg)
 return join(v,ax,dv,da,*f)
def solve(om,t,tol):
 y0=join(x0,v0,tx,tv,q0,w0,tq0,tw0) if om else join(x0,v0,tx,tv)
 r=solve_ivp(rhs,[0,T],y0,method='DOP853',rtol=tol,atol=tol*.02,args=(om,),t_eval=t)
 assert r.success
 return [np.array(z) for z in zip(*(unpack(y) for y in r.y.T))]
def run():
 t=np.linspace(0,T,4097)
 xr,vr,txr,tvr=solve(0,t,1e-12)
 g=G@xr+bc
 qr=B-.5*(g*g)@P
 print('minimum slow center and sufficient lower bound',qr.min(),qr.min()-.18)
 errs=[]
 print('Omega min_q energy_abs x v q_with_free q_slow tangent')
 for om in [32,64,128,256,512,512]:
    check=len(errs)==5
    x,v,dx,dv,q,w,dq,dw=solve(om,t,1e-12 if check else 3e-10)
    phase=om*s*t[:,None,None]
    free=((a@V)*np.cos(phase)+(b@V)*np.sin(phase))@V.T
    E=np.sum(.5*v*v+.125*(x*x@M)*(x*x),axis=(1,2))+np.sum(.5*(q*q+(w@mi)*w+q*(G@x+bc)**2),axis=(1,2))
    sup=lambda z:np.max(np.abs(z))
    vals=[sup(x-xr),sup(v-vr),sup(q-qr-free),sup(q-qr),max(sup(dx-txr),sup(dv-tvr))]
    print(om,*[f'{v:.8g}' for v in [q.min(),sup(E-E[0]),*vals]],flush=True)
    errs.append(vals)
    assert q.min()>.1
 slopes=np.polyfit(np.arange(5),np.log2(errs[:5]),1)[0]
 print('slopes',slopes,'last relative solver check',np.max(np.abs(np.array(errs[4])/errs[5]-1)))
 assert np.max(slopes[[0,1,2,4]])<-.7
if __name__=='__main__':run()
