from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_trapezoid
c=.712768189823743
Q=.8879636367810232;A=c*Q
t=np.arange(441.)
def get(pair,D,h,law='tour'):
 a=Path('../../round'+{'759':'759/zero','758':'758/bare','760':'760/linear'}[pair])
 b=np.loadtxt(a/f'{law}_pair{D}_{h}_440_2.txt').reshape((441,2,3,8))
 s=np.loadtxt(a/f'{law}_iso_{h}_440_2.txt').reshape((441,1,3,8))
 close=b[:,0,:,3]-b[:,1,:,3]
 drift=b[:,:,:,3].mean(axis=1)-s[:,0,:,3]
 incoming=(s[:,:,:,7]-b[:,:,:,7]).mean(axis=1)[:,1]*D/A
 return close,drift,incoming,s[:,0,:,4]
def env(D,h,law='tour'):
 p=Path('../../round762/emission')/f'{law}_pair{D}_{h}_440_2.txt'
 if not p.exists():return None
 return -np.loadtxt(p)[:,2]*D/A
def integrate(f):
 return cumulative_trapezoid(f,t,initial=0)
def basis(D,f):
 scale=2*c*c*A/D**2
 F=integrate(f)
 return scale*D/c*F,scale*integrate(F)
def poly(y,x1,x2):
 mask=(t>=x1)&(t<=x2)
 fit=np.polynomial.Polynomial.fit(t[mask],y[mask],2)
 return np.array([fit.deriv()((x1+x2)/2),fit.deriv(2)((x1+x2)/2)])
if __name__=='__main__':
 for D in [200,240]:
    y,d,f,r=get('759',D,'.04')
    y=y[:,1]
    g=env(D,'.08')
    X,Z=basis(D,g)
    print(D,'final',y[-1],X[-1],Z[-1])
    print('t close predicted residual normalized f/empty speed accel predicted v a')
    for j in range(200,431,10):
        print(j,*np.round([y[j],X[j]+Z[j],y[j]-X[j]-Z[j],f[j],g[j],*poly(y,j-10,j+10)*[1e3,1e6],*poly(X+Z,j-10,j+10)*[1e3,1e6]],6))
