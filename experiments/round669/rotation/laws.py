import sys,csv
from pathlib import Path
sys.path.insert(0,'../../round649/formation')
from run import *
sys.path.insert(0,'../../round600/abelian')
from bands import make
native,base=make(1)
swap=np.load('../../round609/commuting/Cswap.npy')
assert np.allclose(native,M)
laws=dict(n=native,b=base,s=swap)
C=np.array([np.exp(2j*np.pi*(q*j+2*z)/5) for q in range(5)])
basis=dict(n=A,b=C,s=C)
def block(law,k):
    F=np.repeat(np.eye(25),5,axis=0)*np.exp(2j*np.pi*k*np.arange(125)[:,None]/5)/np.sqrt(5)
    return F.conj().T@laws[law]@F
def quartic(law,c):
    d=block(law,0).real;B=block(law,4);I=np.eye(25);mu=m*m
    G=d+2*mu*I;H=B/2+mu*I
    K=.5*(d-G@np.linalg.pinv(d)@G)
    L=.25*B-H@np.linalg.solve(B-4*mu*I,H)
    a=c@basis[law][:,::5]/np.sqrt(2)
    b=abs(a)**2;g=a*a
    return (b@K@b+np.vdot(g,L@g)).real/25
def ydir(p,phases=0):
    return np.fft.fft(np.sqrt(p)*np.exp(1j*phases))/np.sqrt(5)
def random(seed):
    rng=np.random.default_rng(seed)
    c=rng.normal(size=5)+1j*rng.normal(size=5)
    return c/np.linalg.norm(c)
dirs=dict(sel=coeff/np.linalg.norm(coeff),uni=np.eye(5)[0],one=np.ones(5)/np.sqrt(5),pair=ydir([.5,.5,0,0,0]),odd=ydir([.5,0,.5,0,0]),rnd=random(649),chirp=ydir([.2]*5,2*np.pi*np.arange(5)**2/5))
if __name__=='__main__':
 for law in laws:print(law,np.max(abs(laws[law]@basis[law].T-m*m*basis[law].T)))
 for name,c in dirs.items(): print(name,*['%.8g'%quartic(h,c) for h in laws],abs(np.fft.ifft(c))**2*5)
