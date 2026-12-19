from fit import *
import csv
from pathlib import Path
def solve():
    with open('scores.csv','w') as f:
        w=csv.writer(f)
        w.writerow('medium k h mode bias x0 speed skew train late condition signal initial rest_x0 rest_speed rest_skew rate rate_full early late_rate amp_mismatch scalar_mismatch scalar_rate scalar_offset nonlinearity initial_phase'.split())
        for path in sorted(Path('../../round741/boost').glob('*_boost_*.dat')):
            m,k,_,h=path.stem.split('_')
            r,a=[Fit(np.fromfile(str(path).replace('_boost_','_'+s+'_')).reshape(81,1000,3)) for s in ('rest','boost')]
            rest=r.solve()
            for mode,bias in [('charged',0.),('joint',0.),('scalar',0.),('envelope',0.),('phase',0.),('charged',.1),('charged',-.1)]:
                p=a.solve(mode,bias)
                ages=invert(r.ray(*rest[:2]),a.ray(*p[:2]))
                w.writerow([m,k,h,mode,bias,*p,*rest[:3],*ages])
solve()
