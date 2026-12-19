from observe import *
theta=np.load('positive.npy')
for amp in [1.,2.]:
    for ids in [range(4),range(4,8)]:
        baseline=response(ids,0*theta)
        test=response(ids,theta)
        print(amp,ids,'SNR',np.linalg.norm(test-baseline)/1e-5)
    src[:8]*=2
