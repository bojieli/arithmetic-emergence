from mixed import *
import glob
for f in sorted(glob.glob('rawm*0.5_500.0_4_0.npz')):
    d=np.load(f);r=d['r'];A=unpack(d['A'])[1][:,lookup].reshape(len(r),5,5)
    def dominance(X):
        q=np.fft.fft(X,axis=2)
        Q=np.sum(abs(q*r[:,None,None])**2,axis=(0,1))
        return Q/Q.sum()
    print(f,dominance(A),dominance(A[:,y,x].conj()*np.exp(-4j*np.pi*x*y/5)))
