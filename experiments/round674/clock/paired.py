from pathlib import Path
import numpy as np,csv
from scipy.interpolate import CubicSpline
root=Path('../../round496/freefall/compact')
def ratio(A,B,cycles=12):
    # Integer crossings of physical oscillator A, relative to its initial phase.
    assert np.all(np.diff(A)>0)
    a=(A-A[0])/(2*np.pi)
    b=(B-B[0])/(2*np.pi)
    n=int(np.floor(a[-1]))
    f=CubicSpline(a,b)
    return (f(n)-f(n-cycles))/cycles
def rates(arr):
    a,b,c,d=arr.T
    q=ratio(a,b);ref=ratio(c,d)
    return q,ref,(q/ref-1)*1e6
def curves(file):
    a=np.load(file)
    b=np.load(str(file)[:-5]+'1.npz')
    return np.stack((a['phi'],b['phi'],a['rest'],b['rest']),axis=1)
def variants(z):
    n=len(z);index=np.arange(n);f=CubicSpline(index,z)
    yield 'original',z
    for k in [2,4,5]:
        yield 'decimate'+str(k),z[::k]
    rng=np.random.default_rng(674)
    mask=rng.random(n)>.25
    mask[[0,-1]]=True
    yield 'random75',z[mask]
    yield 'offset',z+[.71,4.33,1.25,-5]
    for q in [.03,.15,.4]:
        h=index+q*(n-1)/(2*np.pi)*np.sin(2*np.pi*index/(n-1))
        yield 'common'+str(q),f(h)
        b=z.copy();b[:,1]=f(h)[:,1]
        yield 'Bonly'+str(q),b
    for shift in [1,5,10]:
        b=z.copy()
        b[:,1]=f(np.minimum(index+shift,n-1))[:,1]
        yield 'delay'+str(shift),b
    for delta in [1e-5,1e-4,.001]:
        b=z.copy();b[:,1]=f(index*(1-delta))[:,1]
        yield 'drift'+str(delta),b
def main():
 with open('pair.csv','w') as fs:
    out=csv.writer(fs);out.writerow('file method AB rest shift_ppm ratio_error_ppm normalized_error_ppm'.split())
    for file in sorted(root.glob('ab_*1100_0.npz')):
        z=curves(file)
        a,b,c=rates(z)
        for mode,val in variants(z):
            q,r,w=rates(val)
            out.writerow([file.name,mode,q,r,w,1e6*(q/a-1),w-c])
            if mode=='original':print(file.name,q,r,w)
 rows=list(csv.DictReader(open('pair.csv')))
 for tag in dict.fromkeys(r['method'] for r in rows):
    x=np.array([[float(r[k]) for k in ('ratio_error_ppm','normalized_error_ppm')] for r in rows if r['method']==tag])
    print(tag,'worst ppm',abs(x).max(axis=0))
if __name__=='__main__':main()
