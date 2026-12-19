from run import *
from scipy.signal import savgol_filter
from scipy.integrate import cumulative_trapezoid
def filtered(z):
    b=butter(4,np.array([.23,.55])/np.pi,btype='bandpass',output='sos')
    a=np.pad(z,((96,96),(0,0)),mode='reflect')
    return phase(hilbert(sosfiltfilt(b,a,axis=0),axis=0)[96:-96])
for w in [.40705,.343]:
    t=np.arange(241)
    z=np.column_stack([np.cos(t*w),np.sin(t*w)])
    p=run(z,24)[0];q=filtered(z)
    print('perfect circular',w,'causal vs truth, Hilbert vs truth, end200 end240')
    for j in [200,240]:
        print(j,*(np.max(abs(v[40:j+1]-v[40]-w*t[:j-39])) for v in [p,q]))
print('path diagnostics, tag end span integrated-speed maxAgeError endAgeError endPhaseMismatch slopeDifference')
for tag,m,b,u in pairs():
    p,x,h,q,_=read(m,24);r=read(b,24)[0]
    for j in [200,240]:
        a=slice(40,j+1)
        idx=np.arange(j-39)
        for span in [25,41,61]:
            v=savgol_filter(x[:j+1],span,3,deriv=1)[a]
            target=cumulative_trapezoid(np.sqrt(1-(v/u)**2),initial=0)
            age=np.interp(p[a],r[a],idx)
            err=age-target
            l=idx-idx.mean()
            actualPhaseError=p[j]-np.interp(target[-1],idx,r[a])
            print(tag,j,span,*(f'{z:.7f}' for z in (np.max(abs(err)),err[-1],actualPhaseError,l@err/(l@l))))
