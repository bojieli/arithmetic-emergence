from probe import *
from scipy.interpolate import CubicSpline
from scipy.signal import savgol_filter
def coord(w,z,cycles=3,n=2):
    # iterate on phase labels, smooth slowly varying coefficients using phase bandwidth
    y=w.copy()
    for _ in range(n):
        theta=np.arange(0,y[-1],.25)
        u=CubicSpline(y,z)(theta)
        carrier=u*np.exp(-1j*theta)
        # Gaussian convolution in phase, preserve phase alignment
        from scipy.ndimage import gaussian_filter1d
        zz=gaussian_filter1d(carrier,cycles*4,mode='nearest')
        phase=theta+np.unwrap(np.angle(zz))
        a=zz*np.exp(1j*theta)
        back=u-a
        b=gaussian_filter1d(back*np.exp(1j*theta),cycles*4,mode='nearest')*np.exp(-1j*theta)
        y1=np.unwrap(np.angle(z-CubicSpline(theta,b)(y)))
        y=y1-y1[0]
    return y
def check():
    x=samples('isolated','l')[:721,0]
    u=zeta(x);w=np.unwrap(np.angle(u))
    for h in [2,3,4,6,8,12]:
        for n in [1,3,5]:
            y=coord(w,u,h,n)
            k=np.diff(y)[250:620]
            print(h,n,'std',k.std(),'high',np.diff(k,n=2).std(),'median',np.median(k))
if __name__=='__main__':check()
