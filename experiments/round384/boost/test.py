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
    return ((1+q)*sym(act,q+.5*q*q,t)+(0 if ctrl else sym(G,q,t)),t*p)
 def hess(t,k):
    dq,dp=k[1],-k[0]
    return (dq*sym(act,q+.5*q*q,t)+(1+q)*sym(act,(1+q)*dq,t)+(0 if ctrl else sym(G,dq,t)),t*dp)
 H,K,L=[grad(t,q,p) for t in (1,x,w)]
 P,Q=[(deriv(p,i),-deriv(q,i)) for i in (0,1)]
 J=(w*P[0]-x*Q[0],w*P[1]-x*Q[1])
 F=q+.5*q*q
 e=.5*(p*p+F*act(F)+(0 if ctrl else q*G(q)))
 E=dot(e,1); kw=dot(e,w);px=dot(p,P[1]);pw=dot(p,Q[1]);j=dot(p,J[1])
 g=tuple(a-b for a,b in zip(hess(x,L),hess(w,K)))
 if check:
    def C(s):
        b=q+s*K[1];d=p-s*K[0]
        return bracket(grad(x,b,d),grad(w,b,d))
    eps=2e-6
    fd=(C(eps)-C(-eps))/(2*eps)
    print('nested derivative rel error',abs(fd-bracket(g,K))/abs(kw))
    assert abs(fd-bracket(g,K))<1e-7*abs(kw)
 errs=[abs(bracket(K,H)-px)/abs(px),abs(bracket(L,H)-pw)/abs(pw),abs(bracket(K,P)/E-1),abs(bracket(K,Q))/E,abs(bracket(K,L)-j)/abs(j),abs(bracket(g,K)/kw+1),abs(bracket(P,H))*R/E]
 print('control',int(ctrl),'R h N seed',R,h,N,seed,'errors',*(f'{y:.6g}' for y in errs),flush=True)
 return np.array(errs)
if __name__=='__main__':
 for seed in [0,1]:
    for ctrl in [False,True]:
        for R,h in [(8,1),(8,.5),(8,.25),(16,1),(32,1)]:
            run(R,h,ctrl,seed=seed,check=seed==0 and h==1 and R==8)
 run(8,.5,box=24)
