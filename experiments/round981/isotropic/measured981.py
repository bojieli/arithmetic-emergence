from run import primitive
import sys
sys.path.insert(0,'../../round976/stationary')
from predict import *
def load(tag,m):
    return np.load(f'states_{tag}_{m}.npz')
def phase_age(x,a,c,q):
    cal={q:(phase(a,'project'),np.column_stack([c,V.features(a)[:,1:]]))}
    def read(z):
        return np.column_stack([V.phase(z),emit(z,q,cal,coeff)])
    base=read(a);r=read(x)
    return 1e6*(np.column_stack([CubicSpline(p,T)(u) for p,u in zip(base.T,r.T)])-T[:,None])
def means(v):
    return np.mean(v[992:1073],0)
def slope(v):
    return np.polyfit(T[992:1073],v[992:1073],1)[0]
def show(what,odd,even):
    print(what,'odd',means(odd).round(4),'even',means(even).round(4),'even slope',slope(even).round(4))
def main(m):
    b=load('empty',m)['1.0']
    target=E*primitive(T)[1]
    print(m,'empty peak and RMS absolute errors, integrated signal',np.max(abs(b-target)),np.mean((b-target)**2)**.5,np.trapezoid(b,T))
    c=coord(load('weak',m)['0.0'])
    for q in 'lmp':
        a=load(tag[q],m)
        ref=a['0.0']
        print(q,'isolated max diff vs R950',abs(ref-iso(q,0)).max())
        def read(e):
            y=[phase_age(a[str(e*s)],ref,c,q) for s in [1,-1]]
            return (y[0]-y[1])/2,np.mean(y,0)
        o,v=read(1.)
        show(q,o,v)
        y=1e6*((a['1.0']+a['-1.0'])/2-ref)
        print('even mean neutral',means(y).mean())
        if '0.5' in a:
            o2,v2=read(.5);show('full−scaled half',o-2*o2,v-4*v2)
            g,h=actual(q)
            show('plane',g,h)
            print('ratio RMS odd vs plane, residual RMS odd and even')
            for l,r in [(155,707),(740,1072)]:
                sl=slice(l,r+1)
                rms=lambda x:np.mean(x[sl]**2,0)**.5
                print(l,(rms(o-g)/rms(g)).round(5),rms(o-g).round(3),rms(v-h).round(3))
            # Retain measured R950 calibration, difference against its output on radial baseline
            def alt(s):return ages.read_age(a[s],q,0)
            yp,ym,yb=[alt(k)for k in ['1.0','-1.0','0.0']]
            print('cross calibration deltas',means((yp+ym)/2-yb-v[:,1:]).round(4),'baseline err',means(yb).round(4))
            # Keep matched rest phase lookup and swap only W coordinate.
            c2=coord(iso('l',0))
            print('coordinate swap',means(sum(phase_age(a[k],ref,c2,q) for k in ['1.0','-1.0'])/2-v).round(4))
if __name__=='__main__':
    for m in ['0.5_0.04','1.0_0.04','1.0_0.0625']:main(m)
