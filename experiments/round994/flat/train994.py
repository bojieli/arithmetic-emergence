from src import *
from scipy.signal import fftconvolve
from scipy.optimize import linprog
def kernels(q):
    orig=np.load('../../round987/adjoint/kernel_'+q+'.npz')
    new=np.load('kernel_'+q+'.npz')
    out=[]
    for key in ['B','H']:
        arr=np.vstack([orig[key][0],new[key]])
        diff=np.max(abs(np.r_[1,coeff(q)]@arr-orig[key][1]))
        print('check derivative',q,key,diff)
        assert diff<1.e-8
        out.append(arr)
    b,h=out
    k=np.pad(b,((0,0),(0,h.shape[1]-b.shape[1])))+(np.cumsum(h[:,::-1],1)[:,::-1]-h*.5)/16
    return k
def design(k,w=50):
    x=np.arange(-16*w,16*w+1)/(16*w)
    p=(1-x*x)**4;p*=16/p.sum()
    ans=fftconvolve(k,p[None,:],mode='same',axes=1)[:,(155+w)*16:(1811-w)*16+1:16].T
    return ans[:,1:],1-ans[:,0]
def stable(x,y,reg=.001):
    s=x.std(0)
    z=x/s
    return np.linalg.lstsq(np.vstack([z,np.eye(5)*np.sqrt(len(z)*reg)]),np.r_[y,np.zeros(5)],rcond=1.e-12)[0]/s
def minimax(x,y):
    s=x.std(0)
    m=linprog(np.r_[np.zeros(5),1.],A_ub=np.column_stack([np.vstack([x,-x])/s,-np.ones(len(y)*2)]),b_ub=np.r_[y,-y],bounds=(None,None),method='highs')
    assert m.success
    return m.x[:-1]/s
methods=['raw','R941','ridge','LS','minimax']
def whole(q):
    k=kernels(q)
    x,y=design(k)
    pars=np.array([np.zeros(5),coeff(q),stable(x,y),stable(x,y,0),minimax(x,y)])
    print('coefficients',q,pars)
    z=x-x.mean(0);b=y-y.mean()
    v=b-z@np.linalg.lstsq(z,b,rcond=None)[0]
    print('centered free-intercept LS lower bound SD',np.std(v),'relative',np.std(v)/np.std(y),'scaled singulars',np.linalg.svd(z/z.std(0),compute_uv=False))
    for w in [50,20,100,200]:
        r,t=design(k,w)
        d=r@pars.T-t[:,None]
        print(q,w,'RMS max offset SD span in parts per thousand',np.round(1e3*np.column_stack([np.mean(d*d,0)**.5,np.max(abs(d),0),d.mean(0),d.std(0),np.ptp(d,axis=0)]),6))
    return pars
if __name__=='__main__':
    np.savez('parameters.npz',**{q:whole(q) for q in 'lmp'})
