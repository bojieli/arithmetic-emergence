"""Spatial interpolation sensitivity using 4 and 8 taps, keeping tracks fixed."""
from score import *
def interpolate(bank,center,n):
    q=center/.5+360
    j=np.floor(q).astype(int)
    assert min(j)>=n//2 and max(j)<bank.shape[2]-n//2
    offsets=np.arange(1-n//2,n//2+1)
    C=np.polynomial.polynomial.polyvander(offsets,n-1)
    w=np.polynomial.polynomial.polyvander(q-j,n-1)@np.linalg.inv(C)
    p=bank[np.arange(len(q))[:,None],:,j[:,None]+offsets[None,:]].astype(float)
    return np.einsum('ij,ijk->ik',w,p)
def measure(mode):
    name=f'balanced_{mode}_.02_0_240'
    bank=open_bank(name+'.npy')
    a=np.loadtxt(name+'.txt')
    y={}
    for key,col in columns.items():
        x=a[:,col]
        assert np.max(abs(sample(bank,x)-interpolate(bank,x,6)))<1e-12
        y[key]={}
        for n in [4,8]:
            p,_=phase(interpolate(bank,x,n))
            y[key][n]=p
    return y
if __name__=='__main__':
    rows=list(csv.DictReader(open('results.csv')))
    rest=measure('0')
    out=[]
    for mode in modes[1:]:
        known=[z for z in rows if z['k']==mode]
        if not known:continue
        moving=measure(mode)
        for n in [4,8]:
            for lo,hi in windows:
                delta=[]
                for row in known:
                    if int(row['lo'])!=lo:continue
                    k=row['tracker']
                    ratio=slope(moving[k][n],lo,hi)/slope(rest[k][n],lo,hi)
                    delta.append(ratio-float(row['ratio']))
                    out.append(dict(k=mode,lo=lo,hi=hi,tracker=k,n=n,ratio=ratio,change=delta[-1]))
                print(mode,n,lo,max(abs(np.array(delta))))
    write('interpolation.csv',out)
