import single
from single import *
import csv
with open('windows_odd.csv','w') as out:
    writer=csv.writer(out)
    writer.writerow('tag D lo hi pred net'.split())
    for D in [220,260,300]:
        for tag in 'acd':
            Q=charge(tag)
            single.case(D,Q,6,odd=True)
            p2=np.unwrap(np.angle(np.load(f'pred_{D}_{Q:.6f}_6_2_0.05.npz')['center']))
            def reference(Q):
                z=np.load(f'pred_{D}_{Q:.6f}_1_2_0.05.npz')['center']
                return np.unwrap(np.angle(z))
            single.case(D,Q,1,uniform=True)
            single.case(D,0.,1,uniform=True)
            p0=reference(Q);rest=reference(0.)
            for lo,hi in [(450,600),(700,900),(700,1100),(900,1100)]:
                single.tw=t=np.arange(lo,hi+1)
                single.d=d=(t-t.mean())/np.sum((t-t.mean())**2)
                pred=single.scalar(np.arange(1101),np.array([0]),D,Q)[2]
                val=1e6*((p2-p0)[t]@d)/(rest[t]@d)-pred
                writer.writerow([tag,D,lo,hi,pred,val]);out.flush()
