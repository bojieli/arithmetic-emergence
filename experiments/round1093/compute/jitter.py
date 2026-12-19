"""Exploratory timing stress. Shift the whole observation grid with unknown offset.
No interpolation into the future and no launch-clock input. Use common window 9 through 35.
"""
from score import *
def accuracy(x,delta):
    valid=slice(18+delta,71+delta)
    return x[:,:,valid]
def evaluate(z,n):
    clean=accuracy(z,0)
    model=fit(clean[:24])
    centered=clean[24:24+n]
    out=[test(centered,model).mean()]
    for width in [1,2]:
        idx=range(-width,width+1)
        train=np.concatenate([accuracy(z[:24],j)for j in idx])
        f=fit(train)
        trials=np.concatenate([accuracy(z[24:24+n],j)for j in idx])
        out.extend([test(trials,model).mean(),test(trials,f).mean()])
    return out
print('id synchronized .5unseen .5augmented 1unseen 1augmented')
for j in [8,33,47,50,55]:
    if j<48:
        z=np.load(f'{j//8}_main.npy')[j%8,:,:,0,:]
    else:z=np.load(f'alt/{(j-48)//8}_main.npy')[j%8,:,:,0,:]
    print(j,*np.round(evaluate(z,32 if j<48 else 64),6))
