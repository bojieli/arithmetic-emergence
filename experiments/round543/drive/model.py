from basis import *
from scipy.signal import savgol_filter
from scipy.integrate import cumulative_trapezoid
width=np.array([11.391342399050387,17.519085832520876,9.90151573774035,10.174363015196544])
def model(name):
 b=np.load(name);x=b['x'];X,Y=b['W'].T;U,V=b['R'].T
 u=savgol_filter(x,41,3,deriv=1,delta=.5)
 p=cumulative_trapezoid(u*u/2,dx=.5,initial=0)*np.gradient(np.unwrap(np.angle(X)),.5)
 e=p+(Y/X).imag
 m=p+((Y+x*U+.5*x*x*V)/X).imag
 return x,u,p,e,m
def polarize(i):
 X=np.zeros((2701,n));Q=np.zeros((3,2701,n,n))
 for j in range(n):
    x,u,p,e,m=model(f'raw/{i}_{j}_{j}.npz')
    Q[:,:,j,j]=[p,e,m]
    X[:,j]=x
 for j in range(n):
    for k in range(j+1,n):
        x,u,p,e,m=model(f'raw/{i}_{j}_{k}.npz')
        assert max(abs(x-X[:,j]-X[:,k]))<1e-8
        Q[:,:,j,k]=Q[:,:,k,j]=.5*([p,e,m]-Q[:,:,j,j]-Q[:,:,k,k])
 return X,Q
if __name__=='__main__':
 X,Q=map(np.array,zip(*(polarize(i) for i in range(4))))
 np.savez('polar.npz',X=X,Q=Q)
