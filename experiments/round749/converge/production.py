import numpy as np,sys
from init import c
def one(law,mode,h,fixed,start):
    stem=f'{law}_{mode}_{h}_{fixed}_240'
    a=np.loadtxt(stem+'.txt')
    assert a.shape==(241,5) and np.isfinite(a).all() and np.array_equal(a[:,0],np.arange(241))
    d=np.loadtxt(stem+'.log',usecols=(1,2,3,4,5))
    assert d.shape==(2,5) and (d[:,0]==[0,240]).all()
    v,w=np.polyfit(a[start:,0],a[start:,[1,4]],1)[0]
    return np.array([v/c,w,d[1,4]/d[0,4],a[-1,3]/a[0,3],d[1,3]/d[0,3],a[-1,2]/a[0,2]])
if __name__=='__main__':
 for start in (60,120):
    for h in ('.08','.04','.02'):
        print('start h law corr mode beta omega rms norm ball width ratio prediction error')
        for law,fixed in [('uniform',0),('linear',0),('tour',0),('tour',1)]:
            for mode in ['rest','boost','kick']:
                try:
                    row=one(law,mode,h,fixed,start)
                    rest=one(law,'rest',h,fixed,start)
                except FileNotFoundError:
                    print('missing',law,fixed,mode,h);continue
                beta,w=row[:2]
                ratio=w/rest[1];pred=np.sqrt(1-beta*beta)
                print(start,h,law,fixed,mode,*['%.9g'%r for r in [*row,ratio,pred,ratio-pred]])
        if h=='.02':
            b=one('tour','boost',h,1,start)
            r=one('tour','rest',h,1,start)
            l=one('linear','boost',h,0,start)
            gates=[abs(b[0]-.5)<.02,abs(b[1]/r[1]-np.sqrt(1-b[0]**2))<.003,abs(b[2]-1)<.10 and abs(b[3]-1)<.10 and b[4]>.95,l[2]>1.15*b[2] and l[3]<.8]
            print('gates',list(map(bool,gates)),'joint',all(gates))
