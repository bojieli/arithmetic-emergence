"""Conditional extrapolation from the first 20k, no fitted growth rates."""
from score import *
from scipy.optimize import brentq
labels=['02131','02182','01187','012045','15994']
modes=[np.load('../../round662/engineered/basis_weak_1_0.05_0_0.'+s+'.npz') for s in labels]
V=np.stack([m['x'][6] for m in modes])
Z=np.array([m['z'] for m in modes])
g=Z.real;P=np.array([m['power'].sum() for m in modes])
def timing(c):
 z=abs(c)**2*P/(2*g*11.1054)
 def loss(t):return z*np.expm1(2*g*t)
 times=np.array([brentq(lambda t:loss(t).sum()-q,0,1e9) for q in [1e-5,1e-4,1e-3,1e-2]])
 return times/1e6,loss(times[-1])/.01
def estimate(a,p,q,nuisance=True,shift=0,demod=False):
 at=a[p:q];t=at[:,0]
 w=np.polyfit(t,np.unwrap(np.angle(at[:,1]+1j*at[:,2])),1)[0]
 Y=np.fft.fft(at[:,10:].reshape(-1,25,5),axis=-1)[:,:,4]/5
 if demod:
    phi=np.unwrap(np.angle(at[:,1]+1j*at[:,2]))
    Y*=np.exp(2j*(phi-w*t))[:,None]
 f=np.r_[Z.imag,[.02023,.01146] if nuisance else []]-2*w+shift
 A=np.exp(1j*(t[:,None]-t.mean())*f)
 B=A.conj().T*np.hanning(len(t))
 G=B@A
 C=np.linalg.solve(G,B@Y)[:5]
 coeff=abs(np.diag(C@V.conj().T))
 cosine=coeff/np.linalg.norm(C,axis=1)
 return coeff*np.exp(-g*t.mean()),cosine,np.linalg.cond(G)
if __name__=='__main__':
 import sys
 print('Omega',Z.imag,'gamma',g,'power',P)
 c=abs(np.array([m['coeff'][0] for m in modes]))
 print('R662-W',c,*timing(c))
 print('name start end nuisance shift cond coeff cosine timingM 1%fraction')
 for tag in (sys.argv[1:] or ['common','archive','zero','weak']):
    a,_=load(tag)
    coeff,cos,k=estimate(a,2000,20000,demod=True)
    print(tag,"carrier phase demodulation",coeff,cos,*timing(coeff))
    for p,q,nu,s in [(2000,20000,True,0),(2000,20000,False,0),(2000,20000,True,-2e-5),(2000,20000,True,2e-5),(2000,11000,True,0),(11000,20000,True,0)]:
        coeff,cos,k=estimate(a,p,q,nu,s)
        print(tag,p,q,nu,s,'%.2f'%k,*[' '.join('%.5g'%v for v in row) for row in (coeff,cos,*timing(coeff))])
