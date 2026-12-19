from fit import *
print('h D start A766 A769 emptyGrad errVsEmpty')
for h in ['.04','.08']:
 for D in [200,240]:
    _,_,_,_,_,probe,*_=next(records(767,h,D,36))
    for start in [480,520,540]:
        _,y,Y,phi,a,*_=next(records(766,h,D,36))
        r=reg(np.arange(721),phi,start,720,'p2')
        e=r(integral(integral(2*probe*(D/(D-Y))**2)))[0]
        v=r(y)[0]
        print(h,D,start,fmt(v*1e6,next(z for z in calc((769,h,D,36,start,720))if z[7]=='p2')[8],e*1e6,100*(v/e-1)))
print('h R start mode pFixed pModel pActual pAfter rmsErrFixed rmsErrModel maxMeasuredVsModelPct')
for h in ['.04','.08']:
 for R in [36,28,42]:
    for start in [560,600]:
        for mode in ['bare','i0','p2','i2']:
            ds=np.arange(200,321,20)
            rows=[next(z for z in calc((769,h,D,R,start,760)) if z[7]==mode)for D in ds]
            a,b,g,p=np.array([z[8:12]for z in rows]).T
            slope=lambda x:-np.polyfit(np.log(ds),np.log(x),1)[0]
            rms=lambda x:100*np.mean((x-1)**2)**.5
            print(h,R,start,mode,fmt(slope(b),slope(p),slope(a),slope(a*b/p),rms(a/b),rms(a/p),np.max(abs(g/p-1))*100))
