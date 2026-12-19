import numpy as np,subprocess,os,sys
from scipy.optimize import brentq
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
with open('../../round634/weak/weak_0.bin','rb') as f:
    idx=np.fromfile(f,'i',625).reshape(125,5)
    w=np.fromfile(f,'d',5)
    init=np.fromfile(f,'d').reshape(2,125,801)
M=np.zeros((125,125))
M[np.arange(125)[:,None],idx]=w
i,j,z=np.unravel_index(np.arange(125),(5,5,5))
m=.41562693777745
U=np.array([1.9021130325903068]+[.5877852522924738]*4)
A=np.array([U[(i+3*q)%5]*np.exp(2j*np.pi*(q*j+2*z)/5) for q in range(5)])
assert abs(A@M-m*m*A).max()<1.e-11
coeff=np.array([.69177581,.02803415-.46928567j,.19001402-.06002362j,.19001402-.06002362j,.02803415-.46928567j])
def launch(kind,W,E,h,seed=649,N=800,noise=0):
    r=np.arange(0,N+1,h)
    rng=np.random.default_rng(seed)
    if kind=='native':return init[:,:,::h].copy()
    c=coeff.copy()
    if kind=='uniform':c=np.eye(5)[0]
    if kind=='random':c=rng.normal(size=5)+1j*rng.normal(size=5)
    Y=c@A
    if kind=='all':
        Y=rng.normal(size=125);Y-=Y.mean()
    if kind=='stand':Y=Y.real
    Y/=np.linalg.norm(Y)/np.sqrt(125)
    e=np.exp(-.5*(r/W)**2)
    x=Y.real[:,None]*e
    v=m*Y.imag[:,None]*e
    def energy(a):
        b=x*a*(2+x*a)
        d=4*np.pi*r*r*(.5*a*a*(v**2+(x*r/W**2)**2)+b*(M@b)/8).mean(0)
        return h/3*(4*d[1::2].sum()+2*d[2:-1:2].sum())-E
    a=brentq(energy,.000001,.2)
    X=np.stack([x,v])*a
    X+=noise*rng.normal(size=(2,125,1))*np.array([1.,.4])[:,None,None]*np.exp(-r*r/288)
    return X*r
def run(job):
    tag,kind,W,E,seed,h,dt,T,noise=job
    path='data/'+tag
    X=launch(kind,W,E,h,seed,noise=noise)
    with open(path+'.bin','wb') as f:
        idx.tofile(f);X.tofile(f)
    with open(path+'.txt','w') as out:
        subprocess.run(['./sim',path,str(h),str(dt),str(T)],check=True,stdout=out)
    y=np.loadtxt(path+'.txt')
    a=np.fromfile(path+'.raw','d').reshape(-1,2,125,100//h)
    assert np.all(np.isfinite(a)) and np.all(np.isfinite(y))
    np.savez_compressed(path,y=y,a=a.astype('f'),h=h,dt=dt,job=np.array(job))
    for e in ['.bin','.raw','.txt']:os.unlink(path+e)
    print(job,flush=True)
def config(tag,kind='selected',W=70,E=16,seed=649,h=2,dt=.1,T=40000,noise=0):
    return (tag,kind,W,E,seed,h,dt,T,noise)
def batch(jobs):
    Path('data').mkdir(exist_ok=True)
    with ThreadPoolExecutor(3) as p:list(p.map(run,jobs))
if __name__=='__main__':
    jobs=[config('native','native')]
    for W,E in [(70,16),(100,18.24275)]:
        for kind in ['selected','random','uniform','stand','all']:
            jobs.append(config(kind+str(W),kind,W,E))
    batch(jobs)
