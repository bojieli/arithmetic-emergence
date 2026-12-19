from compare import *
import sys
sigma=float(sys.argv[1]) if len(sys.argv)>1 else 6.
def remove(x):
    # Gaussian filter in time d.p. tail negligible at window extending to t=731
    return gaussian_filter1d(x,sigma,axis=0,radius=27)
for root in [789,790]:
 for f in sorted(Path(f'../../round{root}/volume').glob('*_pair*_.04_760_*.txt')):
    law,job,h,T,dr=f.stem.split('_')
    D=int(job[4:])
    v=np.loadtxt(f).reshape(761,2,3,10)
    for j,R in enumerate([32,40,44]):
        for lo in [560,600]:
            row=[]
            for k in [3,6]:
                x=v[:,:,j,k];power=v[:,:,j,k+1]
                def score(z):
                    y=z[:,0]-z[:,1]
                    # integrate and fit on subwindow using t-dependent detrended means
                    sl=slice(lo,733)
                    u=t[sl];u=u-u.mean()
                    integ=lambda a:np.cumsum(a)-.5*(a+a[0])
                    gauge=integ(integ(2*c**3*Q/(D-y)**2))
                    return np.polyfit(u,y[sl],2)[0]/np.polyfit(u,gauge[sl],2)[0]
                xx=remove(x);p=remove(power);m=remove(power*x)
                row.extend([score(xx),score(m/p),np.std((power/p)[lo:733]),np.std((x-xx)[lo:733])])
            print(law,D,dr,R,lo,'pos mean ratio SDp SDx, both mean ratio SDp SDx',*['%.8f'%a for a in row], 'shifts %',*[100*(row[i]/row[4]-1)for i in [0,1,5]])
