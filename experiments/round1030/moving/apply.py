from pathlib import Path
import numpy as np,sys,hashlib
from scipy.interpolate import CubicSpline
sys.path.insert(0,'../../round1027/rate')
from fitrate import record,ref,indices
from run import phase
sys.path.insert(0,'../../round943/center')
from demod import demod,c
def loadbeta():
    p=Path('../../round1027/rate/coef.npy')
    assert hashlib.sha256(p.read_bytes()).hexdigest()=='ccb531eb7b38b989c798c6860856b5f961e99b642959c2aacb58809750cca362'
    return np.load(p)
beta=loadbeta()
folders={969:'walk',990:'offset',997:'weakwalk',1000:'time',1004:'body',985:'finewalk',1014:'location',1021:'phase',945:'impulse',970:'coast',860:'memory',863:'third'}
def get(r,q,tag,site):
    h='.02' if r in [985,1014] else '.04'
    N=1080 if r in [860,863,970] else 720
    f=f'../../round{r}/{folders[r]}/{tag}_{q}200_{h}_{N}_2'
    d=np.loadtxt(f+'.txt').reshape(N+1,2,3,10)[:,0,1]
    X=np.load(f+'.npy')[:,site]
    assert X.shape==(N+1,125)
    if site==1:
        z=X.reshape(-1,25,5)@np.exp(4j*np.pi*np.arange(5)/5)/5
        p=np.r_[0,np.cumsum(np.angle((z[1:]*z[:-1].conj()).sum(1)))]
        assert abs(p-d[:,6]).max()<1e-8
    return X,demod(d[:,3]/c,d[:,6])[0]
def score(r,q,N=680,start=480,sched='dense',site=1,law='high'):
    uni=r in [945,970]
    a,x=get((863 if q=='p' else 860) if uni else (969 if r==997 else r),q,'isolated' if uni else 'rest',site)
    I=np.arange(start,N+1)
    slope=lambda h,i:np.polyfit(i,h,1)[0]
    u=slope(x[I],I)
    cal=ref(a)[0]
    assert (np.diff(cal)>0).all()
    ix=indices(N+1,sched,1027)
    b=beta['lmp'.index(q)]
    def infer(z,i):
        y,H,_=record(a,z,np.zeros(len(z)),i)
        cor=H[:,:len(b)]@b
        return np.c_[y,y-cor]
    iso=infer(a,ix)
    assert abs(iso-ix[:,None]).max()<1.e-9
    def one(tag):
        z,y=get(r,q,tag,site)
        v=slope(y[I],I)
        pred=1.e6*(np.sqrt((1-v*v)/(1-u*u))-1)
        p=phase(z[ix])
        assert abs(p[0]-cal[0])<1e-12 and p[-1]<cal[-7]
        assert abs(phase(z)[ix]-p).max()<1e-8
        U=infer(z,ix)
        assert np.diff(U,axis=0).min()>0
        A=len(ix)//2
        assert abs(infer(z[:ix[A]],ix[:A])-U[:A]).max()<1e-9
        select=ix>=start
        t=ix[select]
        m=1e6*slope(U[select]-t[:,None],t)
        cubic=1e6*slope(CubicSpline(cal,np.arange(len(cal)))(p[select])-t,t)
        return np.r_[pred,m,m-pred,cubic-m[0]]
    if uni:return one(law)[None,:]
    p,m=one('plus'),one('minus')
    return np.array([.5*(p-m),.5*(p+m)])
def main():
    np.set_printoptions(precision=5,linewidth=110,suppress=True)
    print('Rows odd then even. Columns lab prediction, projected raw, corrected, raw residual, corrected residual, cubic minus raw ppm')
    for lo,hi,sched,site in [(480,680,'dense',1),(480,580,'dense',1),(580,680,'dense',1),(480,680,'random',1),(480,680,'dense',0)]:
        print(lo,hi,sched,'site',site)
        summary=[]
        for n in [969,990,997,1000,1004,985,1014,1021]:
            for q in ('lmp' if n in [969,985,1014] else 'p'):
                try:v=score(n,q,hi,lo,sched,site)
                except FileNotFoundError:
                    print(n,q,'pending')
                    continue
                print(n,q,v)
                if n in [969,990]:summary.append(v[:,3:5])
        a=np.array(summary)
        print('RMS R969/990 odd even residuals',np.mean(a*a,axis=0)**.5,'pass per case count',np.sum((abs(a)<2).all(axis=1),axis=0))
    for n,lo,hi,law in [(945,480,680,'low'),(945,480,680,'high'),(970,480,680,'high'),(970,900,1072,'high')]:
        for q in 'lmp':print(n,q,lo,hi,law,score(n,q,hi,lo,law=law)[0])
if __name__=='__main__':main()
