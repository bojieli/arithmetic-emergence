from score1002 import *
targets=np.load('drive.npz')['pred']
for dt in map(float,sys.argv[1:]):
    for k,hold in enumerate(['stripped','loaded']):
        y=np.array([shifts(q,hold,dt) for q in 'lp'])
        print(dt,hold,methods)
        print('W-P + - odd even',y[0]-y[1])
        target=targets[k,0]-targets[k,2]
        err=(y[0,2]-y[1,2])/target-1
        print('target',target,'relative error',err,'within 5%',max(abs(err))<.05)
