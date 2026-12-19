from study import *
def aligned(n,shift=0):
    axis=np.arange(n)
    f=np.minimum(axis,n-axis)
    g=np.maximum(f,np.roll(f,1))
    a=q[(g[:,None]+f+shift)%len(q)]
    for j in [0,1]:
        assert np.all((idx[:,a]==np.roll(a,-1,1)).any(0))
    assert np.all(a==a[:,(-axis)%n]) and np.all(a==a[(1-axis)%n])
    return np.array([a,a.T])
if __name__=='__main__':
 for n in [32,64,128,256]:
    y=tensor(aligned(n))
    assert abs(y[:,1]).max()<1e-10 and abs(y[:,0]-y[:,2]).max()<1e-10
    print(n,'speed K line parallel transverse branch W neutralGap labelGap cor',*score(y,n)[:10],'max label err',np.max(abs(y[:,0]**.5/target-1)),flush=True)
    np.save(f'aligned{n}.npy',y)
