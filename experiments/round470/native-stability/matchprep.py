from launch import *
from balance import Grid,newton,m
G=Grid(3,500,.25)
w=.394591845
wm=.3844493824309536
scale0=np.load(f'fine_{w}_1.npz')['X']
scale=np.sqrt((m-wm)/(m-w))
Y,u=[np.array([np.interp(G.r*scale,G.r,a) for a in arr.T]).T for arr in (scale0[:,:,0],scale0[:,:,1])]
s=newton(G,1+(Y-1)*scale**2,u*scale**2,w=wm,tol=1e-11)
init(dict(X=np.stack([s['Y'],s['u']],axis=2),r=G.r,w=wm),.25,200,'temp.bin')
np.fromfile('temp.bin')[2:].tofile('match.bin')
