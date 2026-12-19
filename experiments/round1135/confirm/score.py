from forecast import *
sys.path.insert(0,'../../round1125/tilt')
from audit import read,worst
from scipy.signal import sosfiltfilt,butter
from scipy.interpolate import CubicSpline
def band(x,h):
    return sosfiltfilt(butter(4,[1.5*a.m,2.5*a.m],fs=2*np.pi/h,btype='bandpass',output='sos'),x)
def inspect(path,h):
    p=read(path)
    data=a.wave(path)
    assert data['params'][2]==.025 and np.max(abs(p-data['phase']))<1e-8
    print(path,'beat ppm',np.std(band(np.diff(p)/(a.m*h),h)[2100:7900])*1e6)
    return data
def maximum(err):
    return worst(err[2000:],a.s)
def main(name):
    x=inspect(base/'static',1)
    z=inspect(base/name,a.s)
    a.comparison(base/'static',base/name)
    ph=np.array([x['phase'],z['phase']]);age=a.inverse(*ph)
    print('verified max ppm',maximum(age-a.tau))
    est,ag=forecast(name)
    print('measured minus predicted matched',matched(ph)-matched(est))
    for method,f in [('phase',a.inverse(*est)),('age',ag)]:
        print(method,'change worst magnitude',maximum(age-a.tau)-maximum(f-a.tau),'max error any interval',maximum(age-f))
    c,f=inputs(name)
    ac,af=a.inverse(*c),a.inverse(*f)
    eold=(4*af-ac)/3
    enew=(4*age-af)/3
    for tag,r,p in [('old',eold,(4*f-c)/3),('new',enew,(4*ph-f)/3)]:
        print(tag,'extrapolated matched, worst age and worst by phase extrapolation',matched(p),a.windows(r)[:4],a.windows(a.inverse(*p))[:4])
    print('change extrapolated curves worst',maximum(enew-eold))
    print('max age increment changes coarse-fine,fine-third',maximum(ac-af),maximum(af-age))
    interp=lambda v:CubicSpline(a.t,v)(a.tau)
    rms=lambda v:np.mean(abs(v)**2)**.5
    print('early scalar RMS',rms((z['mean']-interp(x['mean']))[:401]))
    P=(ph[1]-interp(ph[0]))/a.m
    L=np.log(abs(z['q']))-interp(np.log(abs(x['q'])))
    high=band(np.diff(P)/a.s,a.s)
    amp=-2*np.sinc(a.m*a.s/np.pi)*CubicSpline(a.t,band(L,a.s))(a.t[:-1]+.5)
    print('matched beat, predicted, difference ppm',*[rms(q[2100:7900])*1e6 for q in (high,amp,high-amp)])
if __name__=='__main__':
    for name in ['axial','tilt3']:main(name)
