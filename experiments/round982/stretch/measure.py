from run import primitive
import sys
from pathlib import Path
sys.path.insert(0,'../../round941/intrinsic')
import integrate
from integrate import *
E=.0031655
def load(q,s,h):
    arg=f'{V.tags[q] if q in V.tags else q}_{h}_0.04.npz'
    f=(f'states_{s}_'+arg) if s>1 else ('../../round981/isotropic/states_'+arg)
    return np.load(f)
# smooth knot-centered interpolation from R976. Needs nominal index, used only as diagnostic.
src=Path('../../round976/stationary/symmetric.py').read_text()
exec('def smooth'+src.split('def smooth')[1].split('    old=')[0])
def calc(q,s,h):
    z=load(q,s,h)
    a=z['0.0']
    x,y=z['1.0'],z['-1.0']
    T=np.arange(len(a))
    late=T[-89:-8]
    assert late[0]==155+552*s+285 and len(late)==81
    c=coord(load('l',s,h)['0.0'])
    cal={q:(phase(a,'project'),np.column_stack([c,V.features(a)[:,1:]]))}
    def read(z):return np.column_stack([V.phase(z),emit(z,q,cal,coeff)])
    b=read(a)
    def age(z):
        r=read(z)
        return 1e6*(np.stack([CubicSpline(p,T)(u)for p,u in zip(b.T,r.T)],1)-T[:,None])
    def stats(o,e):
        pair=np.stack([o,e],1)[late]
        return np.stack([pair.mean(0),np.mean(pair**2,0)**.5,np.einsum('i,ijk->jk',late-late.mean(),pair)/np.sum((late-late.mean())**2)])
    def evaluate(x,y,fn):
        old=integrate.interp
        integrate.interp=fn
        try:a0=age(x);a1=age(y)
        finally:integrate.interp=old
        return stats((a0-a1)*.5,(a0+a1)*.5)
    std=evaluate(x,y,interp)
    alt=evaluate(x,y,smooth)
    zero=np.max(abs(age(a)[late]))
    assert zero<1e-5
    # Counterfactual with no physical shape response. Unit rescaling in normalized features cancels out.
    H,F=primitive(T,s)
    f=make_interp_spline(T,a,k=7)
    tx,ty=[f(T+d*E*H)for d in (1,-1)]
    warp=evaluate(tx,ty,interp)
    symmetric=evaluate(tx,ty,smooth)
    d=np.mean(((x+y)*.5-a)[late])*1e6
    return std,alt,warp,symmetric,d
def run(h,s):
    b=load('empty',s,h)['1.0']
    T=np.arange(len(b))
    H,F=primitive(T,s)
    err=b-E*F
    print('mesh',h,'s',s,'peak abs and RMS error',np.max(abs(err)),np.mean(err**2)**.5,'integral',np.trapezoid(b,T))
    print('columns overlap raw corrected')
    for q in 'lmp':
        std,alt,warp,symmetric,d=calc(q,s,h)
        print(q,'odd and even, mean RMS slope',std.round(5))
        print('sym mean',alt[0].round(5),'delta', (std[0]-alt[0]).round(5),'neutral',round(d,6))
        print('warp deployed / sym',warp[0].round(5),symmetric[0].round(5))
if __name__=='__main__':
    for h in [1.,.5]:
        for s in [1,2,3]:
            if s>1 and not Path(f'states_{s}_empty_{h}_0.04.npz').exists():continue
            run(h,s)
