import numpy as np,glob,sys
from scipy.optimize import minimize_scalar
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
def get(filename):
    d=np.load(filename);A=d['A'].astype(complex);Y=d['y']
    nt=len(Y)
    assert A.shape==(nt,13,5,2)
    for start in range(0,nt-1,2000):
        t=Y[start:start+2000,0]
        C=A[start:start+2000,:,:,0].reshape(len(t),-1)
        D=A[start:start+2000,:,:,1].reshape(len(t),-1)
        x=np.sum(abs(np.fft.ifft(C,axis=0))**2,axis=1)
        w=x.argmax()*2*np.pi/len(t)
        delta=2*np.pi/len(t)
        freq=minimize_scalar(lambda om:-np.linalg.norm(np.exp(1j*om*t)@C)**2,bounds=[w-delta,w+delta],method='bounded',options={'xatol':1e-12}).x
        a=np.exp(1j*freq*t)@C/len(t)
        b=np.exp(2j*freq*t)@D/len(t)
        phase=np.angle(a[np.arange(0,len(a),5)].sum())
        a*=np.exp(-1j*phase);b*=np.exp(-2j*phase)
        def res(c,m):
            return np.sqrt(max(0,1-len(t)*(np.linalg.norm(m)/np.linalg.norm(c))**2))
        y=Y[start:start+2000]
        yield start,freq,a,b,[res(C,a),res(D,b),y[:,1].mean()/Y[0,4],y[:,1].std()/Y[0,4],y[:,3].mean()/Y[0,4],y[-1,6]/Y[0,4],y[-1,7]/Y[0,4],np.max(abs((Y[:,4]+Y[:,7])/Y[0,4]-1)),np.linalg.norm(b)/np.linalg.norm(a)]
def analyze(filename):
    data=list(get(filename))
    tag=filename[:-4]
    np.savez_compressed('feature_'+tag+'.npz',t=[d[0] for d in data],w=[d[1] for d in data],a=[d[2] for d in data],b=[d[3] for d in data],y=[d[4] for d in data])
    for t,w,a,b,y in data:
        if t in [0,10000,48000]:print(tag,t,'%.8f'%w,*('%.5g'%v for v in y),flush=True)
if __name__=='__main__':
    for file in sorted(sys.argv[1:]):
        if Path(file).exists() and not file.startswith(("feature_","energy_","standing_")):analyze(file)
