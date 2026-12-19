import numpy as np,sys
from scipy.fft import fft,ifft,fftfreq
from pathlib import Path
W=np.array([73920,13860,-9240,-2464,2016,264,-231])/78125
D=[1,4,6,9,11,14,16]
def run(R,h,ctrl=False,box=18,seed=0,check=False):
 N=int(np.ceil(box*R/h/10)*10);x=(np.arange(N)-N//2)[:,None,None]*h;w=x.transpose(1,0,2)
 z=np.arange(5)[None,None,:]
 X=x/R;Y=w/R;u=2*np.pi*z/5;v=2*np.pi*np.arange(N)[:,None,None]/5
 A=np.exp(-.5*((X-.51)**2+1.2*(Y-.67)**2))
 B=np.exp(-.5*(1.3*(X+.6)**2+(Y+.25)**2))
 a=u+1.5*X-.9*Y+seed*.37;b=2*u-X+.7*Y+seed*.4
 q=.25*A*(np.cos(a)*(1+.5*np.cos(v))-.31)+.19*B*np.cos(b)*(1+.18*np.sin(2*v))
 p=.13*A*(np.sin(a)*(1+.5*np.cos(v))+.24)+.07*B*np.sin(b)*(1+.18*np.sin(2*v))
 q-=q.mean(2,keepdims=True)
 p-=p.mean(2,keepdims=True)
 mu=float(sys.argv[1])
 powerlaw=int(sys.argv[4])
 def mean(f):return f.mean(2,keepdims=True)
 def mass(f):return mu*mean(f)**(powerlaw-1)
 def variation(q,dq):return mu*(powerlaw-1)*mean(q)**(powerlaw-2)*mean(dq)
 def M(f):
    out=6*f
    for j,c in zip(D,W):
        for s in (j,-j):
            out-=c*(np.roll(f,s,0)+np.roll(f,s,1))
    # The y pair of shifts by ±j*x in z is always ±x mod 5.
    for i in range(5):
        t=f[i::5];out[i::5]-=np.roll(t,i,2)+np.roll(t,-i,2)
    return out/8
 def G(f):
    out=0
    for axis in (0,1):
        t=2*f-np.roll(f,5,axis)-np.roll(f,-5,axis)
        out=out+t/25+(2*t-np.roll(t,5,axis)-np.roll(t,-5,axis))/300
    return out/h**2
 def deriv(f,i):
    # Derivative on each of the five sublattices
    nf=N//5
    v=f.reshape((nf,5,N,5) if i==0 else (N,nf,5,5))
    k=2j*np.pi*fftfreq(nf,5*h)
    return ifft(fft(v,axis=i)*k.reshape((nf,1,1,1) if i==0 else (1,nf,1,1)),axis=i).real.reshape(f.shape)
 def dot(a,b):return np.sum(a*b)*h*h/5
 def bracket(a,b):return dot(a[0],b[1])-dot(a[1],b[0])
 def act(f):return M(f)+(G(f) if ctrl else 0)
 def sym(op,f,t):return .5*(op(t*f)+t*op(f))
 def grad(t,q,p):
    return ((1+q)*sym(act,q+.5*q*q,t)+(0 if ctrl else sym(G,q,t))+t*mass(q),t*p)
 def hess(t,k):
    dq,dp=k[1],-k[0]
    return (dq*sym(act,q+.5*q*q,t)+(1+q)*sym(act,(1+q)*dq,t)+(0 if ctrl else sym(G,dq,t))+t*variation(q,dq),t*dp)

 dt=float(sys.argv[3])
 def force(q):return (1+q)*M(q+.5*q*q)+G(q)+mass(q)
 edge=((abs(x)>=.4*N*h)|(abs(w)>=.4*N*h))[:,:,0]
 def band(a):
    m=N//5
    freq=abs(fftfreq(m))
    z=fft(fft(a.reshape(m,5,m,5,5),axis=0),axis=2)
    return np.sum((abs(z)**2)*((freq[:,None]>.25)|(freq[None,:]>.25))[:,None,:,None,None])/m**2
 ticks={round(t/dt) for t in (0,2,4,8,16,32,64)}
 f=force(q)
 for it in range(max(ticks)+1):
    if it:
        p-=dt*.5*f
        q+=dt*p
        f=force(q)
        p-=dt*.5*f
    if it not in ticks:continue
    H,K,L=[grad(t,q,p) for t in (1,x,w)]
    P,Q=[(deriv(p,i),-deriv(q,i)) for i in (0,1)]
    J=(w*P[0]-x*Q[0],w*P[1]-x*Q[1])
    F=q+.5*q*q
    e=.5*(p*p+(2/powerlaw)*mean(q)*mass(q)+F*act(F)+(0 if ctrl else q*G(q)))
    E=dot(e,1); kw=dot(e,w);px=dot(p,P[1]);pw=dot(p,Q[1]);j=dot(p,J[1])
    g=tuple(a-b for a,b in zip(hess(x,L),hess(w,K)))
    if not it:E0,K0,J0,P0=E,abs(kw),abs(j),abs(px)
    if it in (0,round(16/dt)):
       def C(s):
           b=q+s*K[1];d=p-s*K[0]
           return bracket(grad(x,b,d),grad(w,b,d))
       eps=2e-6
       fd=(C(eps)-C(-eps))/(2*eps)
       print('# derivative',abs(fd-bracket(g,K))/K0)
       assert abs(fd-bracket(g,K))<1e-6*K0

    power=q*q+p*p
    stats=[abs(bracket(g,K)+kw)/K0,abs(bracket(K,L)-j)/J0,abs(bracket(K,H)-px)/P0,abs(bracket(P,H))*R/E,E/E0-1,abs(q.mean(2)).max(),power[edge].sum()/power.sum(),(band(q)+band(p))/power.sum(),q.min(),E0]
    assert np.isfinite(stats).all()
    print(mu,seed,dt,it*dt,*stats,flush=True)
run(32,1,seed=int(sys.argv[2]))
