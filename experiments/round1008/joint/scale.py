from score1002 import *
for k,hold in enumerate(['stripped','loaded']):
    target=np.load('drive.npz')['pred'][k]
    gap=target[0]-target[2]
    def diff(h):
        return shifts('l',hold,.0625,hold,h)-shifts('p',hold,.0625,hold,h)
    full=diff(1.)
    for q in 'lp':states(q,hold,.0625).update(dict(np.load(f'half_{hold}_{q}_0.0625.npz')))
    half=diff(.5)
    print(hold,'half signed',half,'fractional odd error',2*half[2]/gap-1)
    print('even ratio',full[3]/half[3],'odd Richardson',(8*half[2]-full[2])/3,'target',gap)
