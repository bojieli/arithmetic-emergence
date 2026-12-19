from predict import *
from scipy.interpolate import CubicSpline
for D in [200,240]:
    p=Path('../../round759/zero')
    for k in ['pair','iso']:
        a=load(p/('tour_'+k+(str(D) if k=='pair' else '')+'_.04_440_2.txt'))
        a=a[(a[:,1]==0)&(a[:,2]==36)]
        print(D,k,'prefix mismatch',np.max(abs(a-track(k,D,'.04')[:441]),axis=0))
        if k=='pair':pair=a
        else:iso=a
    age=CubicSpline(iso[:,6],t[:441])(pair[:,6])
    print(D,'age W short',slope(age-t[:441],390,440)*1e6)
    for k in ['W','M','P']:
        iso='iso' if k=='W' else k.lower()
        pair='pair' if k=='W' else k.lower()+'w'
        if not path(pair,D,'.04').exists() or not path(iso,D,'.04').exists():continue
        a=track(pair,D,'.04')
        b=track(iso,D,'.04')
        print(D,k,'initial mismatch',np.max(abs(a[0,3:7]-b[0,3:7])))
        age=CubicSpline(b[:,6],t)(a[:,6])
        print(D,k,'age long',slope(age-t,390,440)*1e6)
from scipy.interpolate import PchipInterpolator
for D in [200,240]:
    for i,j in [(390,440),(480,720)]:
        for k in ['M','W','P']:
            pair='pair' if k=='W' else k.lower()+'w'
            iso='iso' if k=='W' else k.lower()
            if not path(pair,D,'.04').exists() or not path(iso,D,'.04').exists():continue
            phi=track(pair,D,'.04')[:,6];ref=track(iso,D,'.04')[:,6]
            def age(T):return CubicSpline(ref[:T],t[:T])(phi)
            vals=[age(j+1),age(721),PchipInterpolator(ref,t)(phi),np.interp(phi,ref,t)]
            print(D,i,j,k,'cubic-short cubic-long PCHIP linear',*[round(slope(x-t,i,j)*1e6,6) for x in vals])
# Post-score sensitivity. Replace all predicted motion by the measured two-body tracks.
from scipy.signal import savgol_filter
for D in [200,240]:
    for k in ['W','M','P']:
        pair='pair' if k=='W' else k.lower()+'w'
        iso='iso' if k=='W' else k.lower()
        if not path(pair,D,'.04').exists() or not path(iso,D,'.04').exists():continue
        a=track('w',D,'.04');H=-a[:,7];G=-a[:,9]
        x=track(pair,D,'.04')[:,3]-track(iso,D,'.04')[:,3]
        y=track('w',D,'.04',s=1)[:,3]-track(pair,D,'.04',s=1)[:,3]
        ret=lambda a:np.interp(t-D/c,t,a,left=0.)
        for n in [25,41,61]:
            def smooth(q,d=0):return savgol_filter(q,n,3,deriv=d)
            C=H+G*smooth(x)+.5*(smooth(x,1)/c)**2+spherical(H,D)*ret(smooth(y))+H*ret(smooth(y,1))/c
            print('measured motion',D,k,n,-1e6*slope(I(C),480,720))
