import numpy as np
from scipy.optimize import root
from scipy.integrate import solve_ivp
def profile(m,n=24):
 a=np.arange(1,2*n,2)
 def f(t,c,i=0):return np.cos(np.asarray(t)[...,None]*a)@(c*(-a*a)**i)
 def res(x,t):
    c=x[:-1];d=2*np.pi*m/5
    v=f(t,c)
    return x[-1]**2*f(t,c,1)+v*(2*v*v-f(t+d,c)**2-f(t-d,c)**2)/16
 t=(np.arange(n)+.5)*np.pi/(2*n)
 sol=root(lambda x:np.r_[res(x,t),sum(x[:-1])-1],np.r_[1.,np.zeros(n-1),np.sqrt(3*(1-np.cos(4*np.pi*m/5))/64)],tol=1e-12)
 x=sol.x
 err=abs(res(x,np.linspace(0,2*np.pi,2001))).max()
 print('profile',m,n,x[-1],x[:6],'residual',err,flush=True)
 assert err<1e-10 and x[-1]>0
 def state(t):
    v=np.asarray(t)[...,None,None]*x[-1]*a+np.arange(5)[:,None]*2*np.pi*m/5*a
    return np.cos(v)@x[:-1],-np.sin(v)@(a*x[:-1]*x[-1])
 return state,2*np.pi/x[-1]
def force(t,y):
 q=y[:5]
 return np.r_[y[5:],-q*(2*q*q-np.roll(q,1)**2-np.roll(q,-1)**2)/16]
def hessian(q):
 c=-q*np.roll(q,-1)/8
 v=np.diag((6*q*q-np.roll(q,1)**2-np.roll(q,-1)**2)/16)
 v[np.arange(5),(np.arange(5)+1)%5]=c
 v[(np.arange(5)+1)%5,np.arange(5)]=c
 return v
def M(k):
 return sum(a*(1-np.cos(j*k)) for a,j in zip([73920,13860,-9240,-2464,2016,264,-231],[1,4,6,9,11,14,16]))/312500
def G(k):
 v=4*np.sin(2.5*k)**2
 return v/25+v*v/300
def scan(state,T,k,r,amp,n):
 # z counter character r shifts the y wave phase by 2πrx/5. k is the w wave number.
 a=M(k[:,None])+M(2*np.pi*r*np.arange(5)/5)
 g=G(k[:,None])/amp**2
 dt=T/n
 mat=np.tile(np.eye(10),(len(k),1,1))
 def acc(t,q):
    v=state(t)[0]
    return hessian(v)@q+(a*v**2+g)[:,:,None]*q
 x,p=mat[:,:5],mat[:,5:]
 f=acc(0,x)
 for it in range(n):
    p-=.5*dt*f;x+=dt*p
    f=acc((it+1)*dt,x);p-=.5*dt*f
 J=np.roll(np.diag(np.r_[np.ones(5),-np.ones(5)]),5,axis=1)
 sym=abs(mat.transpose(0,2,1)@J@mat-J).max()
 det=abs(np.linalg.det(mat)-1).max()
 ev=np.linalg.eigvals(mat)
 growth=np.log(abs(ev).max(axis=1))/T*amp
 return growth,mat,sym,det
if __name__=='__main__':
 for m in [1,2]:
    state,T=profile(m)
    y=np.concatenate(state(0))
    sol=solve_ivp(force,[0,T],y,method='DOP853',rtol=1e-12,atol=1e-14,dense_output=True)
    ts=np.linspace(0,T,200)
    print('T, max direct error',T,abs(sol.sol(ts).T-np.column_stack(state(ts))).max())
    for r in [0,1,2]:
        k=np.linspace(0,np.pi/5,129)
        e,mat,s,d=scan(state,T,k,r,1,2048)
        print('m r',m,r,'zero and peak',e[0],max(e),'at',k[e.argmax()],'sym det',s,d,flush=True)
        np.savetxt(f'm{m}r{r}.txt',np.c_[k,e])
