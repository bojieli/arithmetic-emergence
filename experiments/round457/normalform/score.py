from scipy.ndimage import gaussian_filter1d
import numpy as np,glob
def smooth(x):return gaussian_filter1d(x,25)[125:-125]
def amp(x):return np.sqrt((x*x).mean())
for p in ['1.0','1.2']:
    for l in [.05,.25,1]:
        def get(l):
            x=np.load(f's{p}_{l}.npz')['I']
            return x-x[0]
        a,b=get(l),get(-l)
        odd=(a-b)/2
        even=(a+b)/2
        print(p,l,'rms odd %.7g even %.7g slow odd %.7g slow even %.7g odd/λ %.7g even/λ² %.7g'%(amp(odd),amp(even),amp(smooth(odd)),amp(smooth(even)),amp(smooth(odd))/l,amp(smooth(even))/l**2))
for f in sorted(glob.glob('r*.npz')):
    d=np.load(f)
    t,Q,I=d['t'],d['Q'],d['I']
    n=131072
    freq=np.fft.rfftfreq(n,.4)
    def spec(q):return np.fft.rfft((q-q.mean())*np.hanning(len(t)),n)
    peak=np.argmax(abs(spec(Q)))
    print(f,'T %.4f dQ %.6f dI %.5g I/Q %.5g sdI_slow %.5g'%(1/freq[peak],np.ptp(Q),np.ptp(I),abs(spec(I)[peak]/spec(Q)[peak]),np.std(smooth(I))))
for f in sorted(glob.glob('i1*.npz')):
    data=np.load(f)
    I,R=data['I'],data['R']
    def high(x):return np.std(x[125:-125]-smooth(x))
    def slow(x):return np.std(smooth(x))
    def band(x):
        omega=np.fft.rfftfreq(len(x),.4)*2*np.pi
        return np.linalg.norm(np.fft.rfft((x-x.mean())*np.hanning(len(x)))[(omega>1.6)&(omega<2.2)])
    print(f,'high std %.6g -> %.6g slow std %.6g -> %.6g fifth ratio %.6g'%(high(I),high(I+R),slow(I),slow(I+R),band(I+R)/band(I)))
