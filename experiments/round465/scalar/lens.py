from bound import *
def lens(B,Ls=(20,40,80),bs=(80,160),amp=.005,res=12.,R=80.):
    pars,sol=bound(B,amp,32,1.e-8)
    A=pars[0]
    data=np.array([(l,b,o,beta) for l in Ls for b in bs for o in [-1,1] for beta in (B,0.)])
    l0,b,o,beta=data.T
    k=(l0+.5)/b
    l=l0+o
    dr=1/(max(k)*res)
    r=np.arange(.28*min(b),R*max(bs)+dr,dr)
    x=r*np.sqrt(amp)
    f,fp,g,gp=sol.sol(np.minimum(x,32.))
    s=np.where(x<=32,g*amp,-A/r)
    sp=np.where(x<=32,gp*amp**1.5,A/r**2)
    lap=np.where(x<=32,np.exp(2*s)*amp**2*f*f+B*amp**3*np.exp(2*B*s)*fp*fp,0)
    h2=dr*dr/12
    # Numerov on radial wave after removing first derivative
    q=(k*k)[None,:]*np.exp(-2*beta[None,:]*s[:,None])-((l*(l+1))[None,:]/r[:,None]**2)
    q-=beta[None,:]*lap[:,None]+beta[None,:]**2*sp[:,None]**2
    fac=1+h2*q
    y=np.empty_like(q)
    y[0]=1
    y[1]=(r[1]/r[0])**(l+1)
    for i in range(1,len(r)-1):
        y[i+1]=((12-10*fac[i])*y[i]-fac[i-1]*y[i-1])/fac[i+1]
    # phase at finite radius: outgoing WKB basis (includes local centrifugal barrier)
    for rad in (R/2,R):
        i=min(np.searchsorted(r,rad*max(bs)),len(r)-3)
        der=(8*(y[i+1]-y[i-1])-(y[i+2]-y[i-2]))/(12*dr)
        a=(q[i+1]-q[i-1])/(8*dr*q[i])
        phase=np.angle(der+a*y[i]+1j*np.sqrt(q[i])*y[i]).reshape(-1,2,2)
        delta=phase[:,:,0]-phase[:,:,1]
        bend=np.angle(np.exp(1j*(delta[:,0]-delta[:,1])))
        for ell,imp,val in zip(l0[::4],b[::4],bend):
            print(B,int(ell),int(imp),res,rad*max(bs),'%.10g %.10g'%(val,val*imp/(2*A)))
if __name__=='__main__':
    print('beta l b res R bending ratio')
    for B in [0,1,2,3]:
        lens(B,res=8,R=40)
        lens(B,res=16,R=40)
