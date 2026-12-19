from single import *
from pathlib import Path
def shell(a):
    def diff(l):
        return ((108+l)*a[f'm0_64_{l}'][:,14]-(108-l)*a[f'm0_64_{-l}'][:,14])/(2*l)
    return 1e6*w@((4*diff(1)-diff(2))/3)
for tag in 'acd':
    for D in [220,260,300]:
        for model in ['axis','point']:
            f=Path(f'{model}_{tag}_{D}_9_2_0.05.npz')
            if not f.exists():continue
            z=np.load(f)
            Q=charge(tag)
            p=Path('../freefall/data')
            uni=np.load(p/f'{tag}_{D}_0_uniform_2_0.05_1100.npz')
            def slope(data):return data['phi'][tw]@d
            rest=slope(np.load(p/'b_0_0_rest_2_0.05_1100.npz'))
            src=[np.load(p/f'{tag}_{D}_{j}_reverse_2_0.05_1100.npz') for j in [0,1,-1]]
            S=np.mean([shell(a) for a in src])-shell(uni)
            wave=1e6*w@(z['incoming']+Q/D)
            sc=1e6*w@z['corr'][:,1]
            us,up,_=case(D,Q,1,uniform=True)
            rate=case(220,0.,1,uniform=True)[1]
            H=(np.sqrt(1-z['v'][tw]**2)-1)*(1+z['incoming']+z['corr'][:,1])
            K=1e6*w@H
            emp=1e6*(np.mean([slope(a) for a in src])-slope(uni))/rest
            print('tag D model absolute calibrated phase error, field error, K, x-v errors',tag,D,model,1e6*(slope(z)-up)/rate-emp,wave+sc-us[1]-S,K,z['x'][-1]+np.mean([a['x'][-1] for a in src]),z['v'][-1]+np.mean([a['v'][-1] for a in src]),flush=True)
