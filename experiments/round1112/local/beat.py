"""Check backward-rotation prediction at free mass. No run-specific gains."""
from score import *
from scipy.signal import savgol_filter
def beats(k,s):
    v,q,r=raw(k)
    d=np.sqrt(1-v*v)
    a=np.log(abs(q))
    fast=a-savgol_filter(a,61,3)
    F=CubicSpline(d*np.arange(len(a)),fast)(s)
    # Average the differential over the common proper step.
    return -2*np.sinc(m*(s[1]-s[0])/np.pi)*CubicSpline(s,F)((s[1:]+s[:-1])/2)
def check(k,ref=None):
    ref=ref or ('symr' if k in train else 'tr')
    s,d,x=make(k,ref)
    window=slice(80,-80)
    a=beats(k,s)-beats(ref,s)
    b=np.diff(d[:,0])/np.diff(s)
    high=b-savgol_filter(b,61,3)
    g=np.diff(d[:,1]+1.5*d[:,4])/np.diff(s)
    def rms(u):return np.sqrt(np.mean(u[window]**2))*1e6
    def cor(u,v):return np.corrcoef(u[window],v[window])[0,1]
    print(k,*np.round([rms(high),rms(a),cor(a,high),rms(high-a),rms(b),rms(b-g),rms(b-a-g),rms(b-a)],4))
if __name__=='__main__':
    print('Case high phase RMS, beat pred RMS, correlation, diff RMS, total raw RMS, Gauss RMS, Gauss+beat, beat only')
    for k in train+test:check(k)
    for name,r in [('moving','rest'),('timem','timer'),('finem','finer'),('widem','wider'),('match','rest'),('timematch','timer'),('widematch','wider')]:check(name,r)
