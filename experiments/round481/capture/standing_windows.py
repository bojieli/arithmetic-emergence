import numpy as np,glob
from scipy.optimize import minimize_scalar
for f in sorted(glob.glob('[gsx]100_*_50000.npz')):
 d=np.load(f)
 A=d['A'].astype(complex);Y=d['y']
 print(f)
 out=[]
 for start in range(0,50000,2000):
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
        return np.linalg.norm(a-Z@b)/np.linalg.norm(a),b
    y=Y[start:start+2000]
    a,b=error(u,1);c,e=error(v,2)
    print(start,'%.7f'%freq,*('%.6g'%s for s in [y[:,1].mean()/Y[0,4],y[:,1].std()/Y[0,4],y[:,1].min()/Y[0,4],y[:,6].mean()/Y[0,4],a,c,np.linalg.norm(u.imag)/np.linalg.norm(u)]))
    out.append((freq,b,e))
 np.savez_compressed('standing_'+f,omega=[l[0] for l in out],amp1=[l[1] for l in out],amp2=[l[2] for l in out],samples=A[-2001:-1,::2,:,:],y=Y[-2001:-1])
