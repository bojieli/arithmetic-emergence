from pathlib import Path
import numpy as np
from verify import read
def score(f):
    if not f.is_file() or sum(1 for _ in f.open())<20001:return None
    a=np.loadtxt(f)
    assert a.shape==(20001,11) and np.all(np.isfinite(a)) and np.array_equal(a[:,0],np.arange(0,10000001,500)),f
    t=a[:,0]
    e=4*np.pi*a[:,5:8]
    ref=np.median(e[(t>=30000)&(t<=40000)],axis=0)
    blocks=e[1:].reshape(-1,200,3).mean(axis=1)
    late=blocks[-1]
    hit=np.where(blocks[:,1]<.9*ref[1])[0]
    return dict(ref=ref[1],initial=e[0,1],late=late[1],share=late[1]/14,retention=late[1]/ref[1],ret50=late[0]/ref[0],ret150=late[2]/ref[2],first=(hit[0]+1)*100000 if len(hit) else -1,longMean=blocks[-10:,1].mean()/ref[1],other=late[1]/np.median(e[(t>=50000)&(t<=100000),1]),minE=blocks[:,1].min())
def report():
    names='nsel npair bsel bpair ssel spair buni suni'.split()
    d={name:score(Path(name+'_1e-05_.05.txt')) for name in names}
    missing=[k for k,v in d.items() if v is None]
    if missing:
        print('Awaiting',*missing)
        return
    d['nuni']=score(Path('../../round654/formation/uniform_1e-05_.05.txt'))
    d['nselRef']=score(Path('../../round654/formation/gaussian_1e-05_.05.txt'))
    for name in ['equalsel','equalpair','equaluni']:
        q=score(Path(name+'_1e-05_.05.txt'))
        if q:d[name]=q
    print('name',*d['nsel'])
    for name,v in d.items():
        print(name,*['%.9g'%x for x in v.values()])
    for metric in ['retention','late','ret50','ret150','longMean','other']:
        delta=[d[p+'sel'][metric]-d[p+'pair'][metric] for p in 'nbs']
        print(metric,'native base swap',*['%.7g'%x for x in delta])
        if metric=='retention':
            print('primary',delta[0]>0>max(delta[1:]),'resolved',min(abs(x) for x in delta)>.01)
            print('secondary b',d['bpair'][metric]>d['bsel'][metric]>d['buni'][metric])
            print('secondary s',d['spair'][metric]>d['suni'][metric]>d['ssel'][metric])
if __name__=='__main__':report()
