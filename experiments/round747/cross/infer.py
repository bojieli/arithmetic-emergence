from pathlib import Path
import sys,csv
sys.path.insert(0,'../../round745/reflection')
from fit import *
p743=Path('../../round743/ages')
p746=Path('../../round746/speeds')
def files():
    for fn in sorted(p743.glob('*_boost_*.dat')):
        yield fn,fn.with_name(fn.name.replace('_boost_','_rest_'))
    for fn in sorted(p746.glob('*_boost_*.dat')):
        m,k,_,tag,*tail=fn.stem.split('_')
        yield fn,(p746 if 'fine' in tail else p743)/('_'.join([m,k,'rest',*tail])+'.dat')
def estimate(a,r,mode,bias):
    y=a.solve(mode,bias);z=r.solve()
    age=invert(r.ray(*z[:2]),a.ray(*y[:2]))
    return np.r_[y,z[:3],age]
def run():
    with open('inferred.csv','w') as f:
        w=csv.writer(f)
        w.writerow('file mode bias x0 u b train late condition minsignal init xrest urest brest rate full early last envelope_error scalar_error scalar_rate scalar_offset nonlinear phase_origin'.split())
        for path,ref in files():
            a,r=[Fit(np.fromfile(p).reshape(81,1000,3)) for p in (path,ref)]
            for mode,bias in [('charged',0.),('joint',0.),('scalar',0.),('charged',.1),('charged',-.1)]:
                y=estimate(a,r,mode,bias)
                w.writerow([path.stem,mode,bias,*y])
if __name__=='__main__':run()
