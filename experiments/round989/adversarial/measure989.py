from pathlib import Path
import numpy as np,sys
sys.path.insert(0,'../../round941/intrinsic')
from integrate import *
t=np.arange(2185);idx=t[-89:-8]
path=Path('../../round982/stretch')
def states(q):return np.load(path/f'states_3_{V.tags[q]}_1.0_0.04.npz')['0.0']
def calibrated(q,d):
    a=states(q)
    t0=np.arange(2184*d+1)/d
    r=a if d==1 else np.load(path/f'direct_3_{V.tags[q]}_1.0_0.04.npz')['0.0']
    assert np.max(abs(r[::d]-a))<1e-10
    c=CubicSpline(t,coord(states('l')))(t0)
    cal={q:(phase(r,'project'),np.column_stack([c,V.features(r)[:,1:]]))}
    b=emit(a,q,cal,coeff)
    def age(z):
        y=emit(z,q,cal,coeff)
        return (np.stack([CubicSpline(v,t)(w) for v,w in zip(b.T,y.T)],1)-t[:,None])*1e6
    return age
def measure(q,i,d):
    z=np.load(f'states_{i}_{V.tags[q]}_1.0_0.04.npz')
    age=calibrated(q,d)
    a,b=[age(z[s])for s in ['1.0','-1.0']]
    return np.stack([a,b,(a-b)*.5,(a+b)*.5])
def main(d):
    weights=np.load('weights.npy')
    from design import matrix
    table=[]
    for i in (0,1,2):
        if not Path(f'states_{i}_pure_1.0_0.04.npz').exists():continue
        pred=np.stack([matrix(q,int(i==1))@weights[i]for q in 'lmp'])
        z=np.stack([measure(q,i,d) for q in 'lmp'])
        m=z[:,:,idx].mean(2)
        odd=m[:,2];ev=m[:,3]
        rms=lambda x:np.mean(x*x,0)**.5
        print('case',i,'density',d,'raw corr odd, even, single+, single−, observed−forecast odd by species')
        print(np.column_stack([odd,ev,m[:,0],m[:,1],odd-pred]).round(4))
        print('odd RMS',rms(odd),'spread',np.ptp(odd,0),'even RMS',rms(ev),'single pass',abs(m[:,:2,1])<100)
        print('odd slope',np.einsum('i,jik->jk',idx-idx.mean(),z[:,2,idx])/np.sum((idx-idx.mean())**2))
        print('peak corrected odd within window',np.max(abs(z[:,2,idx,1]),1))
        table.append(m)
    if len(table)==3:
        a,b,c=[v[:,2]for v in table]
        print('ratio null/extreme',rms(a)/rms(c),'corr/raw',rms(a)[1]/rms(a)[0],'delay/extreme',rms(b)/rms(c))
if __name__=='__main__':
    for d in (1,5):main(d)
