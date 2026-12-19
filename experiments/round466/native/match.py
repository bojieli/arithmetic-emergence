from launch import *
from balance import Grid,newton,m
from scipy.optimize import brentq
G=Grid(3,500,.25)
for w in [.407,.394591845,.4089,.412,.414]:
    scale0=np.load(f'fine_{w}_1.npz')['X']
    E=np.load(f'd_fine_{w}_4_1_0.05_200_1600.npz')['y'][0,4]
    def trial(freq):
        scale=np.sqrt((m-freq)/(m-w))
        Y,u=[np.array([np.interp(G.r*scale,G.r,a) for a in arr.T]).T for arr in (scale0[:,:,0],scale0[:,:,1])]
        s=newton(G,1+(Y-1)*scale**2,u*scale**2,w=freq,tol=1e-11)
        assert s is not None
        init(dict(X=np.stack([s['Y'],s['u']],axis=2),r=G.r,w=freq),1,200,'match.bin')
        y=np.loadtxt(subprocess.check_output(['./direct','1','.05','0','match.bin','400','0']).splitlines(),skiprows=1)
        return y[4]-E
    wm=brentq(trial,w-(m-w)*.6,w,xtol=1e-9)
    e=trial(wm)
    y=np.loadtxt(subprocess.check_output(['./direct','1','.05','0','match.bin','400','1600']).splitlines(),skiprows=1)
    print(w,wm,E,e,np.ptp(y[:,-1]),np.ptp(y[:,1]),y[-1,6],flush=True)
    np.savez_compressed(f'match_{w}.npz',y=y,wm=wm)
