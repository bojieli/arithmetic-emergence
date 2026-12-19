from pathlib import Path
import numpy as np,json
from scipy.signal import savgol_filter
from scipy.interpolate import CubicSpline
t=np.arange(421);np.set_printoptions(precision=7,suppress=True)
def fit(q,i=210,j=420):
    return np.polyfit(t[i:j+1],q[i:j+1],1)[0]
def phase(a,c):
    z=a[:,c]+1j*a[:,c+1]
    return -np.unwrap(np.angle(z))
def describe(a):
    F,Q,A,E=a[:,1],a[:,33],a[:,31],a[:,11]
    x=a[:,60]/A;y=a[:,63]/E;z=a[:,64]/Q
    assert np.min(F-Q)>-1e-9 and np.min(A-Q)>-1e-9
    r=np.sqrt(a[:,42]/A-x*x-(a[:,58]/A)**2-(a[:,59]/A)**2)
    print('energy0, loss, balance, charge drift, max B',E[0],a[-1,12]/E[0],max(abs((E+a[:,12])/E[0]-1)),max(abs(Q/Q[0]-1)),max(a[:,32])/A[0])
    print('coreE min end, Apeak A/F max, coreA end, width end',min(a[:,68]/E[0]),a[-1,68]/E[0],max(A/A[0]),max(A/F),a[-1,66]/A[0],r[-1]/r[0])
    print('E Q A speeds, A early, max abs shift A E Q, max|A−Q| position, center Smin and max count Q<=-1',fit(y),fit(z),fit(x),fit(x,0,210),*[max(abs(np.diff(w))) for w in [x,y,z]],max(abs(x-z)),min(a[:,75]),max(a[:,27]))
    print('fast adaptive count',sum(abs(np.diff(x))>=1),'smoothed 15 31 61',*[max(abs(np.diff(savgol_filter(x,l,2)))) for l in [15,31,61]])
    print('phase max increment, min relative magnitude',*[ (float(max(abs(np.diff(phase(a,c))))),float(min(abs(a[:,c]+1j*a[:,c+1]))/abs(a[0,c]+1j*a[0,c+1]))) for c in [69,71,73]])
    return a[-1,68]/E[0]>.8 and r[-1]/r[0]<1.5 and max(abs(x))<189 and a[-1,66]/A[0]>.8
def score(a,b):
    x=a[:,60]/a[:,31]
    for w in [15,31,61]:
        v=np.diff(savgol_filter(x,w,2))
        if max(abs(v))>=1:continue
        tau=np.r_[0,np.cumsum(np.sqrt(1-v*v))]
        for c in [69,71,73]:
            P=phase(a,c);B=phase(b,c)
            res=(P-CubicSpline(t,B)(tau))/fit(B)
            print('window phase raw ratio residual quarters',w,c,fit(P)/fit(B),fit(res),fit(res,210,315),fit(res,315,420))
for r,k in [(1,115),(2,150)]:
  for name,p in [('proj',[f'r{r}_c10_a12_{i}' for i in ['rest',0]]),('restored',[f'r{r}_12_250_{i}' for i in [0,k]])]:
    b,a=[np.loadtxt(Path('data')/(n+'.dat')) for n in p]
    for j,n in enumerate(p):
        args=json.loads(Path('data',n+'.json').read_text())['args']
        assert args==[540,20,.25,420,1,1,0,1.2,1.44,.5,25,0,j*k/1000,1,1]+([1] if name=='restored' else [])
    print(r,name,'rest')
    good=describe(b)
    print(r,name,'moving')
    ok=describe(a)
    if good and ok:score(a,b)
    else:print('pair invalid')
