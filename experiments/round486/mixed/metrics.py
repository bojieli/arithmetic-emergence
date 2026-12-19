from mixed import *
import glob
def check(f):
    d=np.load(f)
    X,r,w=d['A'],d['r'],float(d['w'])
    h=r[1]-r[0];N=X.shape[1]//2
    a=unpack(X); _,F=kernel(X)
    def norm(v):return np.sqrt(4*np.pi*h/25*np.sum(abs(v*r[:,None])**2*weights))
    residual=np.sqrt(2*sum(norm(F[j])**2 for j in range(N+1,3*N+1)))
    pin=abs(X[round(5/h),2,0])*r[round(5/h)]*np.sqrt(8*np.pi*h/25)
    f1=a[1][:,lookup].reshape(len(r),5,5)
    Y=np.fft.fft(f1,axis=2)/5
    prop=np.sum(abs(Y*r[:,None,None])**2,axis=(0,1))
    prop/=prop.sum()
    I=0;P=[]
    for j in range(1,N+1):
        wt=[0,1,2,-2,-1][j%5]
        I+=2*wt*j*w*norm(a[j])**2
        W=np.sqrt(weights)
        mu,V=np.linalg.eigh(M(j)*W[:,None]/W)
        u=V.conj().T@(W*a[j][-1]*r[-1])
        k=np.sqrt((j*w)**2-mu*X[-1,0].mean()**2+0j)
        z=np.exp(2j*np.arcsin(k*h/2))
        P.append(8*np.pi/25*j*w*np.sum(z.imag*abs(u)**2/h))
    print(f,' '.join('%.8g'%v for v in [I,*prop,residual,pin,sum(P),*P]))
if __name__=='__main__':
    print('file I y0 y1 y2 y3 y4 discarded pin predictedPower harmonics')
    for f in sorted(glob.glob('raw*.npz')):check(f)
