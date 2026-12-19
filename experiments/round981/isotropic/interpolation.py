from measured981 import *
from freeze import forecast
import integrate
for q in 'lmp':
    m='0.5_0.04'
    a=load(tag[q],m)
    c=coord(load('weak',m)['0.0'])
    ref=a['0.0']
    # Replay signed histories with an alternative symmetric off-line interpolation.
    import symmetric
    src=Path('../../round976/stationary/symmetric.py').read_text()
    exec('def smooth'+src.split('def smooth')[1].split('    old=')[0])
    def read(e):
        z=[phase_age(a[str(e*s)],ref,c,q)for s in [1,-1]]
        return means(np.mean(z,0))
    old=integrate.interp
    deployed=[read(1.),4*read(.5)]
    integrate.interp=smooth
    alt=[read(1.),4*read(.5)]
    integrate.interp=old
    pred=means(forecast(q,'0.5_0.04_1')[1])
    print(q,'raw and corrected, deployed full, scaled half, smooth full, scaled half, perturbative',np.array([*deployed,*alt,pred])[:,1:].round(5))
    b=np.load(f'fields_{tag[q]}_0.5_0.04_1.npz')
    print('neutral late nonlinear even vs model',np.mean(means((a['1.0']+a['-1.0']-2*ref)*.5e6)),np.mean(means(b['y']*E**2*1e6)))
