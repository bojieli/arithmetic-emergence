from score import *
from scipy.signal import butter,sosfiltfilt
def bp(x,dt):
    return sosfiltfilt(butter(4,[1.5*m,2.5*m],fs=2*np.pi/dt,btype='bandpass',output='sos'),x)
def fastamp(k,s):
    v,q,r=raw(k)
    dt=np.sqrt(1-v*v)
    fast=bp(np.log(abs(q)),dt)
    return -2*np.sinc(m*(s[1]-s[0])/np.pi)*CubicSpline(dt*np.arange(len(q)),fast)((s[1:]+s[:-1])/2)
def compare(k):
    ref='symr' if k in train else 'tr'
    s,d,x=make(k,ref)
    use=slice(80,-80)
    a=fastamp(k,s)-fastamp(ref,s)
    b=np.diff(d[:,0])/np.diff(s)
    high=bp(b,s[1]-s[0])
    g=np.diff(d[:,1]+1.5*d[:,4])/np.diff(s)
    def rms(u):return np.sqrt(np.mean(u[use]**2))*1e6
    print(k,*np.round([rms(high),rms(a),np.corrcoef(a[use],high[use])[0,1],rms(high-a),rms(b),rms(b-g),rms(b-a-g),rms(b-a)],4))
if __name__=='__main__':
    print('Case band phase RMS, beat pred RMS, correlation, diff RMS, total raw RMS, Gauss RMS, Gauss+beat, beat only')
    for k in train+test:compare(k)
