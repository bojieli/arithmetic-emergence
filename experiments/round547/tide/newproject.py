import sys
a0=float(sys.argv[1])
from launch import *
from scipy.special import eval_legendre
def force(x):
    b=x*x
    y=4*b-np.roll(b,1,-2)-np.roll(b,-1,-2)
    for j in range(5):
        y[...,j,:]-=np.roll(b[...,j,:],j,-1)+np.roll(b[...,j,:],-j,-1)
    return x*y/16
def main():
    a=np.load(f'../../round544/tide/emit_{a0}.npy' if a0!=1 else '../../round540/tide/wideemit.npy',mmap_mode='r')
    h=2
    r=np.arange(0,199,2)
    u,wg=np.polynomial.legendre.leggauss(24)
    x,wB=np.polynomial.legendre.leggauss(17)
    PL=np.polynomial.legendre.legvander(x,8)
    Q=charge('a');D=260
    R=h*np.arange(20,241)
    ell=np.arange(9)
    va=-Q*(np.minimum(R[:,None],D)/np.maximum(R[:,None],D))**ell/np.maximum(R[:,None],D)
    def path(*args):
        q=Q+charge('b')/4
        sol=solve_ivp(lambda t,y:(y[1],-q/y[0]**2),(0,1100),[D,0],rtol=1e-12,atol=1e-13,dense_output=True)
        y=sol.sol(np.arange(1101)).T
        y[:,0]+=D
        return CubicSpline(np.arange(1101),y)
    extended.orbit=path
    vb=extended.force(np.arange(0,481,2),2*D,charge('b'),9)[:,20:]-np.eye(9)[0]*charge('b')/(2*D)
    scale=1-2*charge('b')/D
    out=np.zeros((1101,len(r),9,2,5,5),dtype='f')
    rr=np.sqrt(r[:,None]**2+D**2-2*D*r[:,None]*u)
    c=(D-r[:,None]*u)/rr
    idx=(rr-40)/h
    k=idx.astype(int)
    frac=(idx-k)[:,:,None,None,None]
    coeff=np.polynomial.legendre.legvander(c,8)
    pp=np.polynomial.legendre.legvander(u,8)*wg[:,None]*(np.arange(9)+.5)[None,:]
    def project(z):
        Y=z[k]+.5*frac*(z[k+1]-z[k-1]+frac*(2*z[k-1]-5*z[k]+4*z[k+1]-z[k+2]+frac*(3*(z[k]-z[k+1])+z[k+2]-z[k-1])))
        val=np.einsum('rum,rumxz->ruxz',coeff,Y)
        return np.einsum('ul,ruxz->rlxz',pp,val)
    for n in range(1101):
        y=a[n].astype(float)
        v=y+(va+vb[n])[:,:,None,None]
        field=1+(PL@v.reshape(221,9,25)).reshape(221,17,5,5)
        f=((PL.T*(wB*.5)[None,:]*(2*ell[:,None]+1))@force(field).reshape(221,17,25)).reshape(221,9,5,5)
        out[n,:,:,0]=project(y)
        out[n,:,:,1]=project(f)
    np.save(f'wave_{a0}.npy',out)
if __name__=='__main__':main()
