import sys,subprocess,numpy as np
from pathlib import Path
sys.path.insert(0,'../../round1019/center')
import rank
from init import profile,data,c
def setup(tag,T,w,h,dt):
    L=int((T+50)/h)+5
    idx=data('tour')[0]
    _,U=profile(tag)
    U=U.reshape(2,125,-1);U-=U.mean(1,keepdims=True)
    r=np.arange(L)*h
    d=np.clip((96-r*c)/16,0,1)
    f=U[:,:,np.minimum(np.rint(r/.02).astype(int),20000)]*(d**3*(10+d*(-15+6*d)))
    x,y=np.indices((5,5));i=np.arange(25);opp=((-x)%5*5+(-y)%5).ravel()
    cl=(np.searchsorted(i[i<=opp],np.minimum(i,opp))[:,None]*5+np.arange(5)).ravel()
    rep=np.unique(cl,return_index=True)[1]
    assert np.array_equal(f[:,rep][:,cl],f)
    nb=np.sort(cl[idx[:,1:]],1)
    assert np.array_equal(nb[rep][cl],nb)
    f=f[:,rep]
    idx=cl[idx[rep]]
    init=idx.astype('i').tobytes()+f.tobytes()
    return init,cl,L
def model(tag,h,dt,count):
    path=Path(f'{tag}_radial_{h}_{dt}_{count}.npz')
    if path.exists():
        r=np.load(path)
        return r['a'],r['p']
    init,cl,L=setup(tag,219,4,h,dt)
    raw=subprocess.check_output(['./wave',str(L),str(h),str(dt),'219',str(count)],input=init)
    a=np.frombuffer(raw,'d').reshape(-1,196)
    x,p=a[:,:65][:,cl],a[:,130:195][:,cl]*.0031655**2
    if h==.5:np.savez(path,a=x,p=p)
    return x,p
def calc(tag):
    q=dict(weak='l',mixed='m',pure='p')[tag]
    def read(f):return np.load(f'../../round{f}_{q}200_.04_1080_2.npy')[:220,0]
    iso=read(('863/third' if q=='p' else '860/memory')+'/isolated')
    z=(read('938/triple/pair')+read('938/triple/inverse'))/2-iso
    def sphere(dt):
        s=np.load(f'../../round981/isotropic/states_{tag}_0.5_{dt}.npz')
        return ((s['1.0']+s['-1.0'])/2-s['0.0'])[:220]
    y=z-sphere(.04)
    ix=155+4*np.arange(1,17)
    cache=Path(tag+'_cache.npz')
    if cache.exists():
        hold=np.load(cache)
        v,D=hold['v'],hold['D']
    else:
        R,_,_,_=rank.solve(tag,219,4,.5,.04)
        A=R[:,1:].copy()
        t=np.arange(220)
        for j in range(16):A[:,j]+=np.maximum(0,1-np.abs((t-155)/4-j-1))[:,None]
        v=np.gradient(R[:,0],axis=0)[ix]
    def ortho(u):
        d=u-v[:,None,:]*((u*v[:,None,:]).sum(2)/(v*v).sum(1)[:,None])[:,:,None]
        return d.transpose(0,2,1).reshape(2000,-1)
    if not cache.exists():
        D=ortho(A[ix])
        np.savez(cache,v=v,D=D)
    def proj(x):
        Q=ortho(x[ix,None,:])
        return Q-D@np.linalg.lstsq(D,Q,rcond=None)[0]
    n=np.linalg.norm
    def score(label,x):
        print(tag,label,'gross %.5g joint %.5g'%(n(x[ix])/n(y[ix]),n(proj(x))/n(proj(y))),flush=True)
    def theory(folder,m):
        return np.load(f'../../round{folder}/fields_{tag}_{m}.npz')['y'][:220]*.0031655**2
    m04=theory('981/isotropic','0.5_0.04_1')
    p04=theory('976/stationary','0.5_0.04_4')
    score('original',y-(p04-m04))
    score('sphere mismatch',sphere(.04)-m04)
    score('sphere dt.02−.04',sphere(.02)-sphere(.04))
    score('plane mismatch',z-p04)
    for path in sorted(Path('.').glob(tag+'_[0-9]*.npz')):
        f=np.load(path)
        a,p=f['a'],f['p']
        print('axial',path,'relative isolated',n((a-iso)[ix])/n(iso[ix]))
        score('corrected',y-(p-m04))
        score('plane mismatch',z-p)
        score('matched physical',p-m04)
    if len(sys.argv)>2:return
    for h,dt in [(.5,.02),(1.,.02),(2.,.02),(2.8,.02)]:
        a,p=model(tag,h,dt,4)
        print('grid',h,dt,'relative isolated',n((a-iso)[ix])/n(iso[ix]),flush=True)
        score('corrected',y-(p-m04))
        score('plane mismatch',z-p)
if __name__=='__main__':calc(sys.argv[1])
