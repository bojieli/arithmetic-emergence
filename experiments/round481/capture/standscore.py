import glob,numpy as np
from scipy.optimize import minimize_scalar
for f in sorted(glob.glob('[asx]100_*npz')):
 d=np.load(f)
 A=d['A'].astype(complex)
 Y=d['y']
 print(f,'max |I| %.4g'%abs(Y[:,8]).max(),'max imaginary amplitude %.5g'%abs(A.imag).max())
 for start in sorted(set([0,10000,len(Y)-2001])):
    t=Y[start:start+2000,0]
    u=A[start:start+2000,:,:,0].reshape(len(t),-1)
    v=A[start:start+2000,:,:,1].reshape(len(t),-1)
    C=u.real
    x=np.sum(abs(np.fft.rfft(C,axis=0))**2,axis=1)
    w=x.argmax()*2*np.pi/len(t)
    delta=2*np.pi/len(t)
    freq=minimize_scalar(lambda om:-np.linalg.norm(np.exp(1j*om*t)@C)**2,bounds=[w-delta,w+delta],method='bounded',options={'xatol':1e-12}).x
    def error(a,n):
        Z=np.stack([np.cos(n*freq*t),np.sin(n*freq*t)],1)
        b=np.linalg.lstsq(Z,a,rcond=None)[0]
        return np.linalg.norm(a-Z@b)/np.linalg.norm(a),np.linalg.norm(b[1])/np.linalg.norm(b)
    print(start,'w %.7f E50 %.5f E100 %.5f E200 %.5f residual1 %.5f residual2 %.5f imagShare %.5f'%(freq,*Y[start:start+2000,1:4].mean(axis=0)/Y[0,4],error(u,1)[0],error(v,2)[0],np.linalg.norm(u.imag)/np.linalg.norm(u)))
