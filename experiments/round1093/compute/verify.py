from runner import *
with np.load('media.npz')as data:
    print('pol norm',np.mean(v*v),'neutral',v.mean())
    for j in [8,33,47]:
        x=data['media'].reshape(-1,125,125)[j]
        y=data['scenarios'][24:25]
        r=execute('./pilot',x[None],y)[0,0]
        u=np.load(f'{j//8}_main.npy')[j%8,24]
        print('ID',j,'max_error',np.max(abs(r-u)),flush=True)
        assert np.max(abs(r-u))<1e-8
