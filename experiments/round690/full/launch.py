"""Independent t0 check using an envelope basis. Memory scales with the cube size alone."""
import numpy as np
import sys

def launch(N,h,rot,eps):
    with open('init.bin','rb') as f:
        edges=np.fromfile(f,'<i4',625).reshape(125,5)
        seed=np.fromfile(f,'<f8').reshape(2,2,125)
    x,y,z=np.ogrid[-N:N+1,-N:N+1,-N:N+1]
    x,y,z=x*h,y*h,z*h
    r2=x*x+y*y+z*z
    def R(angle):
        c,s=np.cos(angle*rot),np.sin(angle*rot)
        return np.array([[1,0,0],[0,c,-s],[0,s,c]])
    def change(A,n):return np.roll(np.roll(A,n,axis=1),n,axis=0)
    B=change(R(.43),2)@change(R(-.71),1)@R(.28)
    G=B.T@np.diag([1/1.15**2,1.15**2,1])@B
    np.testing.assert_allclose(np.linalg.det(G),1)
    e=sum(q*G[i,j]*p for i,q in enumerate([x,y,z]) for j,p in enumerate([x,y,z]))
    a=np.exp(-e/9800)+eps*(x-2*y+3*z)/np.sqrt(14)/35*np.exp(-r2/2450)
    b=np.exp(-r2/288)
    u,v=seed[:,0],seed[:,1]
    # q=(1+u)^2-1 in the five-dimensional envelope basis
    Q=np.array([2*u[0],2*u[1],u[0]**2,2*u[0]*u[1],u[1]**2])
    H=(4*Q-Q[:,edges[:,1:]].sum(2))@Q.T/64/125
    M=v@v.T/250
    H[:2,:2]+=M
    def quadratic(hh,fs):
        return sum((hh[i,j]+(hh[j,i] if j<i else 0))*p*q
                   for i,p in enumerate(fs) for j,q in enumerate(fs[:i+1]))
    potkin=quadratic(H,[a,b,a*a,a*b,b*b])
    M=u@u.T/250
    gg=np.zeros_like(a)
    lap=np.zeros_like(a)
    for i in range(3):
        def diff(f):
            w=np.moveaxis(f,i,0)
            g=np.zeros_like(w)
            d=np.zeros_like(w)
            g[2:-2]=(-w[4:]+8*w[3:-1]-8*w[1:-3]+w[:-4])/(12*h)
            d[1:-1]=(w[2:]+w[:-2]-2*w[1:-1])/h**2
            d[2:-2]=(-w[4:]+16*w[3:-1]-30*w[2:-2]+16*w[1:-3]-w[:-4])/(12*h*h)
            d[0]=2*(w[1]-w[0])/h**2
            d[-1]=2*(w[-2]-w[-1])/h**2
            return np.moveaxis(g,0,i),np.moveaxis(d,0,i)
        ga,da=diff(a)
        gb,db=diff(b)
        gg+=quadratic(M,[ga,gb])
        lap+=a*(M[0,0]*da+M[0,1]*db)+b*(M[1,0]*da+M[1,1]*db)
    wt=lambda z:np.where(abs(z)==N*h,.5,1.)
    nb=sum((abs(z)==N*h).astype(float) for z in (x,y,z))
    boundary=2*N*nb/np.maximum(r2,1)
    d=(potkin+gg)*h**3
    et=((potkin-lap+boundary*quadratic(M,[a,b]))*wt(x)*wt(y)*wt(z)).sum()*h**3
    d[r2>10000]=0
    return np.array([d[r2<=2500].sum(),d.sum(),et]+[(d*q).sum()/d.sum() for q in (x,y,z,x*x,y*y,z*z,x*y,x*z,y*z,x*y*z)])

def main():
    for n,path in [(32,'../../round675/open/pilot.txt'),(80,'../../round675/open/main.txt')]:
        axis=launch(n,320/n,0,0)
        ref=np.loadtxt(path)[0,1:4]
        np.testing.assert_allclose(axis[:3],ref,rtol=1e-9)
        generic=launch(n,320/n,1,.05)
        print('h',320/n,'axis',axis[:3],'max error',abs(ref-axis[:3]).max())
        print('generic E50 E100 total center100 second moments xyz',generic)
        if n==32 or sys.argv[1:]:
            path='plus.txt' if n==32 else sys.argv[1]
            check=np.loadtxt(path,ndmin=2)[0,np.r_[1:4,8:17,21]]
            np.testing.assert_allclose(check,generic,rtol=1e-8,atol=1e-8)
            print('generic max error',abs(check-generic).max())

if __name__=='__main__':main()
