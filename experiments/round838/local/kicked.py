import sys
sys.path.insert(0,'../../round817/local')
import validate as tests
from validate import *
def archived(tag,gradient,mode):
    if mode=='0':
        src=Path('../../round806/finest' if tag=='weak' else '../../round813/transfer/'+tag)
        gradient='0'
    else:src=Path('../../round823/kicks/'+tag)
    return src/f'balanced_{mode}_.02_{gradient}_240.txt'
tests.path=archived
cases=[(tag,gradient,mode)for tag in ['weak','mixed','pure']for mode in ['.18','.32']for gradient in ['0','.0003','-.0003']]
def scorekick(tag,gradient,mode):
    a,z,p,h,q,d=record(tag,gradient,mode)
    _,_,r,*_=record(tag,'0','0')
    assert np.all(np.diff(r[40:])>0)
    age=np.array([np.interp(p[i],r[40:i+1],np.arange(i-39),left=np.nan,right=np.nan) for i in range(40,len(p))])
    t=np.arange(len(p))
    file=archived(tag,gradient,mode).with_suffix('.log')
    log=np.loadtxt(file,usecols=(4,))
    assert len(log)==2
    for end in [200,240]:
        s=slice(40,end+1);dt=t[s]-40
        slope=lambda y:np.polyfit(dt,y[s],1)[0]
        v=slope(a[:,1]);ratio=slope(p)/slope(r)
        peak=lambda y:np.max(abs(y))
        target=np.sqrt(1-(v/.713625356)**2)
        err=age[:len(dt)]-target*dt
        step=np.diff(p[23:end+1])
        fit,overlap=d[:end-22,:2].min(0)
        yield dict(profile=tag,g=gradient,k=mode,end=end,v=v,ratio=ratio,rateError=ratio-target,agePeak=peak(err),ageFinal=err[-1],
                   missing=np.sum(np.isnan(err)),minfit=fit,minoverlap=overlap,minstep=step.min(),maxstep=step.max(),
                   denseDrift=peak(p[s]-h[s]),raw=peak(p[s]-q[s]),retention=log[1]/log[0])
if __name__=='__main__':
    save('rates',[row for f in cases for row in scorekick(*f)])
    rng=np.random.default_rng(804)
    rows=[]
    for g in [5,1,7,10]:
        ts=masks(g,rng)
        rows.extend(row for case in cases for row in subsample(*case,ts,g))
    save('events',rows)
    save('bounds',[row for case in cases for row in envelope(*case)])
