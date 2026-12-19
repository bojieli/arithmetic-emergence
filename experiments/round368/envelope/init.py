from profile import *
from scipy.interpolate import CubicSpline
for dx,L in [(.08,96),(.04,96),(.08,144)]:
 r,u,v,B,S=solve(1,1,dx,L)
 f=CubicSpline(np.r_[0,r,L],np.r_[0,u,0],extrapolate=False)
 packet=lambda a:np.nan_to_num(f(r/a))
 np.stack([u,r*v,packet(.8),packet(1.2)]).tofile(f'i{round(dx*100)}_{L}')
