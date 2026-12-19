import sys
sys.path.insert(0,'../../round815/disorder')
from ensemble import *
period=2.5
m_max=mass.max()
bmin=T.min()
VV=[(v,float(v[:,0]@M@v[:,0])) for v in Vblocks]
def primitive(method):
    if method=='unbiased':w=np.ones((4,N))
    if method=='drift':w=np.array([.55,.05,.2,.2])[:,None]*np.ones((4,N))
    if method=='slab':
        x=np.array(G)[:,0]
        w=np.where((x[idx]==0)&(x==0),10.,1.)
    law=w/w.sum(0)
    Q=np.zeros((N,N));Q[np.arange(N),idx]=law
    stat=w.sum(0)/w.sum()
    assert abs(stat@Q-stat).max()<1e-11
    return Q,stat
def paths(method,L,n,seed):
    # Group all independent realizations, sample backward-conditioned bridge transitions.
    Q,stat=primitive(method)
    rng=np.random.default_rng([886,seed,L])
    u=rng.random((L,n))
    initial=rng.choice(N,size=n,p=stat)
    # after convergence to < 2e−14 relative Q^j is constant to solver precision
    q=np.eye(N)
    back=[q[:,initial]]
    for j in range(L):
        q=Q@q
        back.append(q[:,initial])
        if np.max(abs(q/stat-1))<2e-14: break
    x=initial;p=[]
    for j in range(L):
        p.append(x)
        y=idx[:,x]
        w=Q[x,y]*back[min(L-j-1,len(back)-1)][y,np.arange(n)]
        p2=np.cumsum(w,axis=0)
        x=y[(p2<p2[-1]*u[j]).sum(0),np.arange(n)]
    assert np.array_equal(initial,x)
    return np.array(p).T
def bounds(b,p=period,exact=False):
    L=len(b)
    h=p/L;t=h*h
    gap=4*bmin*np.sin(np.pi/L)**2/t
    assert gap>m_max
    a=1/(1/b).mean(0)
    z=np.cumsum(a/b-1,axis=0);z-=z.mean(0)
    cov=(z.T@z)/L
    dz=np.cumsum(z,axis=0)
    norm=dz.var(0)
    low=[];up=[];lim=[];true=[]
    for v,m in VV:
        k=v.T@(a[:,None]*v)
        trial=k+t*(v.T@((cov*(M-m*np.eye(N)))@v))
        penalty=t*t*max(m,m_max-m)**2/(bmin*(1-m/gap))
        correction=penalty*(v.T@(norm[:,None]*v))
        lo=np.linalg.eigvalsh(trial-correction)
        hi=np.linalg.eigvalsh(trial)
        low.extend(lo);up.extend(hi);lim.extend(np.linalg.eigvalsh(k))
        if exact:
            real=np.linalg.eigvalsh(operator(b,h,m,v))
            assert np.min(real-lo)>-1e-9 and np.min(hi-real)>-1e-9
            true.extend(real)
    low=np.array(low);up=np.array(up);lim=np.array(lim)
    assert low.min()>0
    gap_hi=max(np.sqrt(up.max()/low[0])-1,1-np.sqrt(low.min()/up[0]))
    gap_lo=max(np.sqrt(low.max()/up[0])-1,1-np.sqrt(up.min()/low[0]),0)
    # Neutral lower bounded also by K(0), and concavity increases speed
    zlo=np.sqrt(max(lim[0],low[0]))/c-1
    zhi=np.sqrt(up[0])/c-1
    zgap=np.max(np.abs(np.sqrt(lim/lim[0])-1))
    shift=max(np.max(np.abs(np.sqrt(low/lim)-1)),np.max(np.abs(np.sqrt(up/lim)-1)))
    return np.array([gap_lo,gap_hi,zgap,zlo,zhi,np.sqrt(lim[0])/c-1,shift]),np.array(true)
def run():
    import csv
    with open('cases.csv','w') as f:
        writer=csv.writer(f)
        writer.writerow('method L seed gaplo gaphi sep biaslo biashi sepBias shift'.split())
        for i,name in enumerate(['unbiased','drift','slab','tour']):
            if name!='tour':
                _,pi=primitive(name)
                print('limit',name,pi.min(),pi.max(),fast(1/(pi@(1/T)))[9],fast(1/(pi@(1/T)))[0],flush=True)
            for L in [125,250,500,1000,2000,4000,8000]:
                if name=='tour':
                    # Compute on primitive subcell, keeping h fixed.
                    cell=[bounds(tour,period*125/L)[0]]
                else:
                    cell=[bounds(T[path])[0]for path in paths(name,L,64,i)]
                for j,row in enumerate(cell):writer.writerow([name,L,j,*row])
                print(name,L,np.median(cell,axis=0),flush=True)
if __name__=='__main__':run()
