from score import *
def sensitivity():
    verify()
    rows=list(csv.DictReader(open('prediction.csv')))
    files=[Path(r['case']+'_1e-05_.05.txt') for r in rows]
    if any(measurement(f) is None for f in files):
        print('Awaiting the 16 full histories.')
        return
    arr=np.stack([np.loadtxt(f) for f in files])
    t=arr[0,:,0]
    E=4*np.pi*arr[:,:,5:8]
    def rho(x):
        return np.corrcoef(np.arange(len(x)),rankdata(-x))[0,1]
    def summary(tag,x):
        print(tag,*['%.7g'%v for v in [rho(x),x.min(),x.mean(),x.max(),x[:4].mean(),x[-4:].mean(),x[:4].mean()-x[-4:].mean()]])
    print('metric rho min mean max top4 bottom4 difference')
    for j in range(3):
        ref=np.median(E[:,(t>=30000)&(t<=40000),j],axis=1)
        late=E[:,t>9900000,j].mean(axis=1)
        for name,q in [('early',ref),('late',late),('retained',late/ref),('share',late/14)]:
            summary(name+str((j+1)*50),q)
    print('refStart refEnd lateWidth rho n95 difference')
    for lo,hi in [(30000,40000),(10000,20000),(50000,100000),(100000,200000)]:
        base=np.median(E[:,(t>=lo)&(t<=hi),1],axis=1)
        for width in (100000,500000,1000000):
            frac=E[:,t>10000000-width,1].mean(axis=1)/base
            print(lo,hi,width,rho(frac),sum(frac>.95),frac[:4].mean()-frac[-4:].mean())
    ref=np.median(E[:,(t>=30000)&(t<=40000),1],axis=1)
    late=E[:,t>9900000,1].mean(axis=1)
    frac=late/ref
    rs=[rho(np.delete(frac,k)) for k in range(16)]
    print('leave-one-out retention range',min(rs),max(rs))
    blocks=E[:,1:,1].reshape(16,100,200).mean(axis=2)
    hit=blocks<.9*ref[:,None]
    sustained=hit[:,:-2]&hit[:,1:-1]&hit[:,2:]
    print('name absolute share sustained_start_block_end')
    for r,e,h in zip(rows,late,sustained):
        z=np.where(h)[0]
        print(r['case'],e,e/14,int((1+z[0])*100000) if len(z) else 'censored')
if __name__=='__main__':sensitivity()
