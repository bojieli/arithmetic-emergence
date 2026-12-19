import numpy as np
from scipy.optimize import minimize_scalar
from scipy.signal import find_peaks
from scipy.special import eval_genlaguerre
from score import test
def wave(tag,partial=False):
 d=np.fromfile(tag+'.wave')
 X=d[:len(d)//8*8].reshape(-1,8)
 if not partial:assert len(X)==60001
 t=np.arange(len(X))*2+30000
 return t,X
mu=.172745751406263
Q=11.35/(4*np.pi)
l=np.sqrt(3.5**2+mu*Q*Q)-.5
r=np.arange(1,5)*40
def shape(j):
 n=l+1+j
 y=2*r*mu*Q/n
 v=y**(l+1)*np.exp(-y/2)*eval_genlaguerre(j,2*l+1,y)
 return v/v[1]
def frequencies(t,x,bg=False):
 # Single Hann spectrum summed over r=80,120. Identify strongest peaks without restricting near predictions.
 win=np.hanning(len(t));win/=win.sum()
 Y=x*win[:,None]
 a=np.fft.rfft(Y[:,1:3],n=524288,axis=0)
 W=np.fft.rfftfreq(524288,2)*2*np.pi
 P=(abs(a)**2).sum(1)
 peaks=find_peaks(P)[0]
 order=peaks[np.argsort(P[peaks])[::-1]]
 def vec(w):return np.exp(-1j*w*(t-t.mean()))@Y
 def peak(w):return -np.linalg.norm(vec(w)[1:3])
 def refine(w):return minimize_scalar(peak,bounds=(w-.00001,w+.00001),method='bounded',options={'xatol':1e-12}).x
 freqs=[refine(w) for w in W[order[:5]]]
 print('five highest',freqs,'amplitudes',[-peak(w) for w in freqs])
 w=np.sort(freqs[:2])
 if bg:return w
 print('beat period',2*np.pi/np.diff(w)[0])
 for j,f in enumerate(w):
    s=vec(f)
    th=shape(j);b=s/s[1]
    cos=abs(th@b)/np.linalg.norm(th)/np.linalg.norm(b)
    print('omega',f,'complex radial ratio',b,'theory',th,'cos',cos)
 return w
if __name__=='__main__':
 import sys
 for tag in (sys.argv[1:] or ['second','sponge','wide','fine']):
    t,x=wave(tag,partial=len(sys.argv)>1)
    print(tag,t[-1])
    w=frequencies(t[5000:-1],x[5000:-1,:4])
    print('background projected spectrum')
    frequencies(t[5000:-1],x[5000:-1,4:],bg=True)
