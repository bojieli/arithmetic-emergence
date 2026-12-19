from pathlib import Path
import numpy as np, sys
from scipy.integrate import cumulative_trapezoid as integ
sys.path.insert(0,'../../round996/neutral')
from forecast import trajectory,c,age,fit
from scipy.interpolate import CubicSpline
a=np.load('../../round1014/location/walk.npz')
ids=a['ids'][:,1:]
def M(x):return (4*x-sum(x[:,p] for p in ids.T))/8
cases={969:(32500,.04),990:(65000,.04),985:(65000,.02),1014:(224500,.02)}
xx=trajectory(False)[0]
def integrate(y):
    return np.polyfit(np.arange(480,681),integ(y,initial=0,axis=0)[480:681],1)[0]*1e6
def primitive(n):
    j,h=cases[n];o=j+int(100/h)
    k=int(np.ceil((1.45*720+178)/h))+4
    U=h*(c*c/a['T'][a['v'][o-k:o+k]]-1)
    O=np.vstack([np.zeros(125),np.cumsum(U,axis=0)])
    O-=O.mean(0)
    return O,k+j-o
def kernel(tag,step=.08,mode='full',R=96):
    A=np.load('../../round494/moving/'+tag+'.npz')['A']
    x,y=np.indices((5,5));i=np.arange(25);opp=((-x)%5*5+(-y)%5).ravel()
    lookup=np.repeat(np.searchsorted(i[i<=opp],np.minimum(i,opp)),5)
    rr=np.arange(0,R+step/2,step)
    H=CubicSpline(np.arange(len(A))*.02*c,A)(rr)
    m=H[:,0,lookup].mean(1);u=np.gradient(m,step,edge_order=2)
    w=rr.copy();w[0]=1
    def inv(z):return -integ(z[::-1],rr[::-1],axis=0,initial=0)[::-1]
    K=-.5*(rr**2)*inv(u/w**3)
    out=0;base=0
    for k in range(13):
        F=1+H[:,0,lookup]
        for j in range(1,5):
            v=np.exp(1j*j*(4*np.pi*np.arange(125)/5-2*np.pi*k/13))
            F+=2*(v*(H[:,2*j-1,lookup]+1j*H[:,2*j,lookup])).real
        G=np.gradient(F,step,axis=0,edge_order=2)
        if mode=='charged':G-=u[:,None]
        if mode=='neutral':G[:]=u[:,None]
        mf=M(F);mf2=M(F*F)
        base+=.5*np.mean(F*mf2,axis=1)/13
        one=G*(.5*mf2+F*mf)
        two=G*G*(.5*mf+.5*F)
        off=np.hstack([-.125*G*G[:,p]*F[:,p] for p in ids.T])
        out+=np.hstack((one,two,off))/13
    # average S2 off contributions separately
    P=out.reshape(len(rr),6,125)
    P[0]=0
    P[:,0]/=w[:,None];P[:,1:]/=w[:,None,None]**2
    P=inv(P)*(-.5/c**2/125)
    print('test',tag,step,mode,'central,Poisson',m[0],-np.trapezoid(rr*base,rr)/c**2,flush=True)
    return rr,P,K
def evaluate(n,args):
    j,h=cases[n]
    O,i=primitive(n);rr,P,K=args
    r=round(rr[-1]/h)
    # offsets in axial cells
    d=np.arange(-r,r+1)
    z=d*h
    p=CubicSpline(rr,P)(abs(z))
    p[:,0]*=z[:,None];p[:,1:]*=z[:,None,None]**2
    chi=np.load('../../round1015/free/'+str(n)+'chi.npy')
    f=np.diff(chi);L=len(chi)//2
    signal=[]
    for t in range(0,round(3/h)+1):
        b=[]
        for l in [t,-t]:
            D=O[i+l-r:i+l+r+1]
            def ip(x,y):return np.sum(x*y)
            one=ip(D,p[:,0])
            two=ip(D*D,p[:,1])+sum(ip(D*D[:,q],p[:,k+2])for k,q in enumerate(ids.T))
            trans=ip(f[L+l-r:L+l+r],CubicSpline(rr,K)(abs(z[:-1]+.5*h)))
            b.append(np.array([one,two,trans])*h)
        signal.append(.5*(b[0]-b[1]))
    signal=np.array(signal)
    U=CubicSpline(np.arange(len(signal))*h,signal)(xx)
    return integrate(U)
if __name__=='__main__':
    for name in ['pure','mixed','weak']:
        k=kernel(name)
        for n in cases:
            y=evaluate(n,k)
            print(n,name,'one two trans',*y,'sum',sum(y),flush=True)
