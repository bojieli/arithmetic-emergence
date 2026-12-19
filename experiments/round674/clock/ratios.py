import json,csv
import numpy as np
from pathlib import Path
from scipy.interpolate import CubicSpline
from scipy.optimize import least_squares,minimize_scalar,brentq
from scipy.signal import find_peaks
P=Path('../../round604/compact')
def fit(y):
    n=len(y);i=np.arange(n);w=np.hanning(n)
    a=(y-y.mean())/y.std()
    size=n*64
    z=abs(np.fft.rfft(a*w,size));z[:64]=0
    u=np.argmax(z)*2*np.pi/size
    # multiple harmonics and slow drift. No dimensional frequency supplied.
    k=np.arange(1,min(4,int(np.pi/u))+1)
    s=i/(n-1)-.5
    def cost(v):
        M=np.column_stack([np.ones_like(s),s,np.cos(np.outer(i,k*v)),np.sin(np.outer(i,k*v))])
        b=M*np.sqrt(w[:,None]);c=a*np.sqrt(w)
        return np.linalg.norm(b@np.linalg.lstsq(b,c,rcond=None)[0]-c)
    return minimize_scalar(cost,bounds=(u*.98,u*1.02),method='bounded',options={'xatol':1e-12}).x
def slope(y):
    t=np.arange(len(y));w=np.hanning(len(y));q=t-t.mean()
    return y@(w*q)/np.sum(w*q*q)
def change(y,f,m):
    return 1e6*(f(y[-m:])/f(y[:m])-1)
def high(y,q):
    # high peak near the second harmonic, in units of the measured carrier
    n=len(y);i=np.arange(n);w=np.hanning(n)
    a=(y-y.mean())/y.std()
    def cost(v):return -abs((w*a)@np.exp(1j*v*i))
    return minimize_scalar(cost,bounds=(1.9*q,2.1*q),method='bounded',options={'xatol':1e-12}).x
def events(y):
    # constant threshold 60% of range, crossing in positive orientation
    c=y.min()+.6*np.ptp(y)
    roots=np.flatnonzero((y[1:]>c)&(y[:-1]<=c))
    f=CubicSpline(np.arange(len(y)),y-c)
    return np.array([brentq(f,i,i+1) for i in roots])
def estimate(x):
    y=x[:,1]
    a=x[:,2]-x[:,0]
    q=fit(y);rf=high(a,q)/q
    pts=events(y)
    scale=np.arange(len(pts))
    i=CubicSpline(scale,pts)(np.arange(0,len(pts)-1,1/16))
    rp=high(CubicSpline(np.arange(len(a)),a)(i),np.pi/8)/(np.pi/8)
    z=events(a)
    count=np.count_nonzero((z>=pts[0])&(z<pts[-1]))
    return change(y,fit,round((len(y)-1)*.4)+1),rf,rp,count/(len(pts)-1),len(pts)-1,q
def main():
    x=np.load(P/'blind.npz')['raw']
    labels=json.load(open(P/'sealed.json'))['cases']
    with open('single.csv','w') as f:
        out=csv.writer(f);out.writerow('mode case real_ppm counter_ppm error_ppm spectral_ratio event_ratio count_ratio periods carrier_sample'.split())
        for j,X in enumerate(x.transpose(2,0,1)):
            t=labels[j]['start']
            p=np.load(P/f'data/case{j}.npz')['fixed'][t:t+len(X)]
            observed=[]
            idx=np.arange(361)
            for name,d in [('full',idx),('even',idx[::2]),('third',idx[::3]),('quarter',idx[::4]),('nonlinear',idx+4*np.sin(idx/360*np.pi)),('gap',np.delete(idx,[84,229,300]))]:
                Y=X[d] if d.dtype.kind=='i' else CubicSpline(idx,X)(d)
                phase=p[d] if d.dtype.kind=='i' else CubicSpline(idx,p)(d)
                drift,*z=estimate(Y)
                true=change(phase,slope,round(.4*(len(phase)-1))+1)
                out.writerow([name,j,drift,true,drift-true,*z])
            for gain in (.00001,.0001,.001,.01):
                Y=X.copy();Y[:,0]*=(1+gain)
                drift,*z=estimate(Y)
                true=change(p,slope,145)
                out.writerow(['split'+str(gain),j,drift,true,drift-true,*z])
    for mode in ['full','even','third','quarter','nonlinear','gap','split1e-05','split0.0001','split0.001','split0.01']:
        rows=[r for r in csv.DictReader(open('single.csv')) if r['mode']==mode]
        vals=np.array([[float(r[k]) for k in list(rows[0].keys())[2:]] for r in rows])
        if mode=='full':base=vals;print('full\n',base)
        print(mode,'max error ppm, drift change, ratio changes, R2 range',np.max(abs(vals[:,2])),np.max(abs(vals[:,0]-base[:,0])),np.max(abs(vals[:,3:6]-base[:,3:6]),axis=0),np.ptp(vals[:,3]))
if __name__=='__main__':main()
