from score1002 import *
from scipy.signal import fftconvolve
sys.path.insert(0,'../../round987/adjoint')
from kernel import parts
def kernels(q,hold):
    if hold=='loaded':
        f=np.load(f'kernel_{q}.npz')
        return f['B'],f['H']
    orig=np.load('../../round987/adjoint/kernel_'+q+'.npz')
    new=np.load('../../round994/flat/kernel_'+q+'.npz')
    return [np.vstack([orig[key][0],new[key]])for key in ['B','H']]
def predict(q,hold):
    B,H=kernels(q,hold)
    beta=np.column_stack([np.ones(5),np.load('../../round994/flat/parameters.npz')[q]])
    v=np.load('../../round999/common/drive.npz')['v']
    wave=np.polynomial.Polynomial([1,0,-1])**4
    t=np.arange(-800,801)/800
    norm=16/wave(t).sum()
    g=50*norm*wave.integ()(t)
    e=fftconvolve(B,(norm*wave(t))[None],mode='same',axes=1)
    f=fftconvolve(np.cumsum(H[:,::-1],1)[:,::-1],np.diff(g,prepend=g[0])[None,::-1],mode='same',axes=1)
    a=(e+f[:,:e.shape[1]])[:,205*16:1762*16:16]
    x=beta@a
    pred=(a@v)*3165.5
    if hold=='loaded':
        direct=np.load(f"direct_{q}.npy")
        print(q,'adjoint - direct',pred-direct)
        assert abs(pred-direct).max()<1.e-3
    t=np.arange(552*16+1)/16
    G,J=parts(t,1,552).sum(0)
    G=fftconvolve(B,G[None,::-1],mode='valid',axes=1)
    J=fftconvolve(H,J[None,::-1],mode='valid',axes=1)
    slide=(beta@(G+J[:,:G.shape[1]]))[:,155*16:1260*16:16]*3165.5
    print(q,hold,'raw and derivatives',pred.round(5),'clocks',np.round(beta@pred,3))
    print('unit probes SD and span in 1/1000',np.round(np.stack([x.std(1),np.ptp(x,axis=1)])*1000,5))
    for j,d in enumerate(slide):
        print(methods[j],'sweep min max std crossings',round(min(d),3),round(max(d),3),round(d.std(),3),np.sum(d[1:]*d[:-1]<0))
    return x,slide,beta@pred
def spectrum(x):
    # best frequency sinusoid on 1/8th-bin grid (descriptive only)
    n=len(x)
    y=x-x.mean()
    k=abs(np.fft.rfft(y,n=n*8)).argmax()
    t=2*np.pi*k*np.arange(n)/(8*n)
    basis=np.stack([np.ones(n),np.cos(t),np.sin(t)],1)
    f=basis@np.linalg.lstsq(basis,y,rcond=None)[0]
    return 8*n/k,1-np.mean((f-y)**2)/np.mean(y*y)
def compare(q):
    x,s,g=predict(q,'stripped')
    y,t,h=predict(q,'loaded')
    print('loaded / stripped SD ratio',y.std(1)/x.std(1))
    print('cross-prep correlation',[np.corrcoef(a,b)[0,1]for a,b in zip(x,y)])
    for j in [0,1,2]:
        u=np.array([[np.std(c[:500])*1.e3,np.std(c[-500:])*1.e3,*spectrum(c)] for c in [x[j],y[j]]])
        print('unit pulses',methods[j],'early vs late SD then period, fraction of variance for stripped and loaded',u.round(5))
    return s,t,h
if __name__=='__main__':
    outputs=[compare(q)for q in 'lmp']
    a=np.stack([x[:2]for x in outputs])
    np.save('slides.npy',a)
    prev=np.loadtxt('../../round987/adjoint/delay.csv',skiprows=1,delimiter=',')[:,1:].T.reshape(3,2,-1)
    print('R987 sweep max error',abs(a[:,0,:2]-prev).max())
    print('W-P gap tangent',outputs[0][2]-outputs[2][2])
