from orient import *
def odd_direct(y,gain=1.,delta=0):
    ids=np.arange(delta,12500,5)
    high=y[42:69].reshape(27,-1);low=y[38:11:-1].reshape(27,-1)
    z=np.arange(-13,14)/13
    quad=np.ones(27)
    quad[1:-1:2]=4
    quad[2:-1:2]=2
    wt=quad*(1-z*z)**4/39
    dd=quad*(-8*(1-z*z)**3+48*z*z*(1-z*z)**2)/h**2/39
    def direct(x):
        n=x[D[ids]]
        return -.5*x[ids]*(.75*x[ids]**2-n[:,:42]**2@b)-gain*(x[ids,None]-n[:,42:])@g
    return (dd@(high[:,ids]-low[:,ids])-wt@np.stack([direct(r)-direct(l) for r,l in zip(high,low)]))/2
if __name__=='__main__':
    rng=np.random.default_rng(54899)
    y=rng.normal(1,.2,(81,20,625))
    for gain in [1.,.64]:
        A=mat(y,gain)
        for _ in range(3):
            z=rng.choice([-1,1],20)
            print('identity',gain,abs(odd_direct(reorder(y,z),gain)-A@z).max())
    even=(y+y[::-1])/2
    print('even norm',np.linalg.norm(mat(even)))
    print('constant norm',np.linalg.norm(mat(even*0+1)))
