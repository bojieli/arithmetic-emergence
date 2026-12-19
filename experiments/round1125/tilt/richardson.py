from score import a,np,Path,CubicSpline
from scipy.signal import butter,sosfiltfilt
t,m=a.t,a.m
def band(x,h):
    return sosfiltfilt(butter(4,[1.5*m,2.5*m],fs=2*np.pi/h,btype='bandpass',output='sos'),x)
def rms(x):return np.mean(abs(x[2100:7900])**2)**.5*1e6
def rich(x):return (4*x[1]-x[0])/3
def decompose(z,x):
    # Compare on the moving sensor grid, using a rest cubic in each channel separately
    # to avoid a phase alias from interpolation of the carrier.
    s,u=a.s,a.tau
    interp=lambda y:CubicSpline(t,y)(u)
    phase=(z['phase']-interp(x['phase']))/m
    logamp=np.log(abs(z['q']))-interp(np.log(abs(x['q'])))
    high=band(np.diff(phase)/s,s)
    amp=-2*np.sinc(m*s/np.pi)*CubicSpline(t,band(logamp,s))(t[:-1]+.5)
    print('Beat measured, from magnitude, error ppm',rms(high),rms(amp),rms(high-amp))
    return phase,logamp,high
def compare(n,tilt,coarse_only=False):
    a.s=np.sqrt(1-(n/10)**2);a.tau=a.s*t
    dirs=['../../round1109/isolation','../../round1116/timestep'] if n==2 else ['../../round1114/transfer','../../round1123/timestep']
    slopes=[];res=[];rests=[];moves=[];projections=[]
    for k,d in enumerate(dirs):
        if k and coarse_only:return
        base=Path(d)/'compact'
        ref=base/('fullrest' if n==2 else 'rest')
        mov=(Path('../../round1117/tilt' if k==0 else '.')/'compact'/f'tilt{n}') if tilt else base/'axial'
        x,z=a.wave(ref),a.wave(mov)
        r,q=x['phase'],z['phase']
        print(n,'tilt' if tilt else 'axial',.1/(k+1))
        projections.append(decompose(z,x))
        slopes.append(1e6*(a.fit(q)/a.fit(np.interp(a.tau,t,r))-1))
        res.append(a.inverse(r,q)-a.tau)
        rests.append(r);moves.append(q)
    print('matched slope coarse fine extrapolated',*slopes,rich(slopes))
    r=rich(res);p=a.inverse(rich(rests),rich(moves))-a.tau
    for tag,d in [('age',r),('phase',p)]:
        print('extrapolated via',tag,'worst ppm, starts, ends, sign',*a.windows(a.tau+d)[:4],'max age',max(abs(d)),'endpoint',d[-1])
    print('difference interpolations',max(abs(r-p)))
    print('extrapolated RMS phase/m, logamp, beat x1e6',*[rms(rich(x)) for x in zip(*projections)])
if __name__=='__main__':
    import sys
    for n in [2,3]:
        for tilt in [True,False]:compare(n,tilt,'--coarse' in sys.argv)
