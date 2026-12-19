from analyze import *
from scipy.interpolate import make_interp_spline
def test(q,site,m):
    idx=T[480:681]
    a=load('rest',q)[:,site]
    t=np.arange(720*m+1)/m
    x=make_interp_spline(T,a,k=15)(t)
    f=coord(load('rest','l')[:,site])
    cal={q:(phase(x,'project'),np.column_stack([CubicSpline(T,f)(t),V.features(x)[:,1:]]))}
    def rates(fn):
        u=emit(a,q,cal,fn)
        pair=[]
        for tag in ('plus','minus'):
            z=load(tag,q)[:,site]
            r=emit(z,q,cal,fn)
            age=np.column_stack([CubicSpline(v,T)(w)for v,w in zip(u.T,r.T)])-T[:,None]
            pair.append(np.polyfit(idx,age[idx],1)[0]*1e6)
        return np.round(pair,4)
    print(q,site,m,'raw corrected',rates(coeff),'raw norm',rates(lambda q:transfer.weights('lmp','l',3)))
if __name__=='__main__':
    for q in sys.argv[1]:
        for m in (1,2,4):test(q,1,m)
