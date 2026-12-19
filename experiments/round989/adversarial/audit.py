from measure989 import *
from design import primitive
def control(dt):
    f=np.load(f'control_2_pure_1.0_{dt}.npz')
    if dt==.04:
        for d in [1,5]:
            age=calibrated('p',d)
            a,b=[age(f[k])for k in ['0.5','-0.5']]
            u,v=measure('p',2,d)[2:,idx].mean(1)
            print('density',d,'full minus scaled half odd and even',u-(a-b)[idx].mean(0),v-2*(a+b)[idx].mean(0))
        return
    w=np.load('../../round984/stretch/s3_fields_weak_1.0_0.0625_4.npz')['a']
    c=coord(w);p=f['0.0']
    print('isolated difference',np.max(abs(p-np.load('../../round984/stretch/s3_fields_pure_1.0_0.0625_4.npz')['a'])))
    cal={'p':(phase(p,'project'),np.column_stack([c,V.features(p)[:,1:]]))}
    base=emit(p,'p',cal,coeff)
    def age(z):
        y=emit(z,'p',cal,coeff)
        return np.stack([CubicSpline(v,t)(r[idx])-idx for v,r in zip(base.T,y.T)],1)*1e6
    x,y=[age(f[k]) for k in ['1.0','-1.0']]
    print('coarse odd and even', (x-y).mean(0)/2,(x+y).mean(0)/2)
if __name__=='__main__':
    z=np.load('control_2_empty_1.0_0.04.npz')['1.0']
    e=np.load('weights.npy')[2]@primitive(t,2)[:,1]*.0031655
    print('free shell',abs(z-e).max(),np.trapezoid(z,t))
    for dt in (.04,.0625):control(dt)
