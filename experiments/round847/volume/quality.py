from score import *
def test_quality():
    bank=open_bank('balanced_.48_.02_0_240.npy')
    a=np.loadtxt('balanced_.48_.02_0_240.txt')
    details=[]
    for key,col in columns.items():
        c=a[:,col];x=sample(bank,c)
        p,d=run(x@V,24)
        for lo,hi in windows:
            good=slice(lo-23,hi-22)
            fail=t[lo:hi+1][d[good,0]<.8]
            z=c[lo:hi+1]-a[lo:hi+1,1]
            u=t[lo:hi+1]-120
            J=np.column_stack([np.ones_like(u),u,u*u])
            rms=np.sqrt(np.mean((z-J@np.linalg.lstsq(J,z,rcond=None)[0])**2))
            details.append(dict(tracker=key,lo=lo,hi=hi,minFit=min(d[good,0]),bad=len(fail),first=fail[0] if len(fail) else '-',last=fail[-1] if len(fail) else '-',positionRMS=rms,minstep=min(np.diff(p[lo:hi+1])),maxstep=max(np.diff(p[lo:hi+1]))))
    write('quality.csv',details)
if __name__=='__main__':test_quality()
