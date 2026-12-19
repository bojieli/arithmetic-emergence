from launch import *
from scipy.ndimage import map_coordinates,spline_filter1d
y=np.load('emit.npy',mmap_mode='r').mean((3,4),dtype=float)
s=spline_filter1d(y,axis=1,order=3)
mu,wg=np.polynomial.legendre.leggauss(48)
for mirror in [False,True]:
    z=np.load('a_b_220_9_1_0.05.npz')
    D=220-(0 if mirror else z['x'][tw,None,None])+np.zeros((201,1,1))
    R0=np.arange(60,101,4)[None,:,None]
    def val(T,R):
        rr=np.sqrt(D*D+R*R-2*D*R*mu)
        cos=(D-R*mu)/rr
        coords=np.array(np.broadcast_arrays(T,(rr-60)/2))
        obs=0
        for m in range(9):obs+=map_coordinates(s[:,:,m],coords,order=3,prefilter=False)*eval_legendre(m,cos)
        return (obs@(.5*wg))*(2 if mirror else 1)
    center=val(tw[:,None,None],R0*0)
    def delta(l):
        return ((R0+l)[:,:,0]*val(tw[:,None,None]-R0+l,R0+l)-(R0-l)[:,:,0]*val(tw[:,None,None]-R0-l,R0-l))/(2*l)
    shell=(4*delta(1)-delta(2))/3
    print('mirror',mirror,'center',1e6*w@center[:,0],'shell bias',1e6*w@(shell-center))
