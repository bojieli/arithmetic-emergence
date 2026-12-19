from score import *
from scipy.ndimage import gaussian_filter1d
for r in (769,770,771):
 i=load(r,'iso')[:,0,1,:]
 print('layout',r,'wiso',np.polyfit(i[560:,0],i[560:,6],1)[0],'iso central norm final/initial',i[-1,5]/i[0,5],'rms',i[-1,4]/i[0,4])
 for start,end in [(560,760),(580,740),(600,760),(520,720)]:
    res=[]
    for D in range(200,321,20):
        pair=load(r,f'pair{D}')[:,:,1,:]
        t=i[:,0]
        y=pair[:,0,3]-pair[:,1,3]
        phi=[i[:,6],pair[:,:,6].mean(1)]
        fixed=integral(integral(2*c**3*q/(D-y)**2))
        def estimate(mode,y=y):
            a=reg(t,phi,start,end,mode)
            return a(y)[0]/a(fixed)[0]
        row=[estimate(m)for m in ['p2','i2','i0','p3','p4']]
        if end<=740:row.append(estimate('bare',gaussian_filter1d(y,5)))
        res.append(row)
    result=np.array(res)
    print('interval',start,end,'p2 i2 i0 p3 p4 [lowpass] means',result.mean(0),'max diff vs p2',abs(result-result[:,0:1]).max(0))
    if start==560:print(result[:,0])
