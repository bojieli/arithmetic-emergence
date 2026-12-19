from fractional import *
from scipy.interpolate import make_interp_spline
import clockredact
c=Clock(train())
integer=json.load(open('sealed.json'))['cases']
cases=json.load(open('clock.json'))['cases']
rates=[float(p['trueY']) for p in csv.DictReader(open('scores.csv')) if p['mode']=='primary']
for k,obs in enumerate(cases):
    t=obs['start']-400
    r=obs['step']
    g=obs['gain']
    times=t+np.arange(361)*r
    raw=np.load(f'data/spatial_case{k}.npz')['raw'][:500]
    for method in (1,3,5,7):
        y=g*make_interp_spline(np.arange(500),raw,k=method)(times)
        T,R,D,G,L,B,bias,v=c.solve(y)
        item=integer[k]
        print(method,k,T-t,(R+1-r)*1e6,D-item['distance'],G-g,max(abs(L-complex(*item['left'])),abs(B-complex(*item['right']))),v-rates[k],flush=True)
