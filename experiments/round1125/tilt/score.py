import sys
from pathlib import Path
sys.path.insert(0,'../../round1114/transfer')
import receiver as a
import numpy as np
from scipy.interpolate import CubicSpline
def compare(n,check=False):
    v=n/10; a.s=np.sqrt(1-v*v);a.tau=a.s*a.t
    if not check:
        base=Path('../../round1116/timestep/compact' if n==2 else '../../round1123/timestep/compact')
        ref=base/('fullrest' if n==2 else 'rest')
        axial=base/'axial'
    else:
        ref=Path('../../round1103/moving/compact')/('symr' if n==2 else 'tr')
        axial=Path('../../round1107/strain/compact')/f'ax{n}'
    if not all(p.with_suffix('.npz').exists() for p in (ref,axial)):
        print(n,'control pending');return
    x=a.wave(ref)
    rms=lambda z:np.mean(abs(z)**2)**.5
    interp=lambda z:CubicSpline(a.t,z)(a.tau)
    for j,p in enumerate([axial,Path('compact')/f'tilt{n}']):
        if j and check:break
        if not p.with_suffix('.npz').exists():print(n,'tilt pending');continue
        z=a.wave(p);assert z['params'][3]==v
        a.comparison(ref,p)
        S=z['mean']-interp(x['mean'])
        Q=z['q']-interp(x['q'])
        Phi=(z['phase']-interp(x['phase']))/a.m
        if not j:initial=rms(S[:401])
        print('early scalar RMS,ratio',rms(S[:401]),rms(S[:401])/initial)
        for window in [slice(0,401),slice(2000,None)]:
            print(window,'scalar RMS, fundamental relative RMS, phase/m RMS',rms(S[window]),rms(Q[window])/rms(interp(x['q'])[window]),rms(Phi[window]))
        O=a.windows(a.inverse(x['phase'],z['phase']))[0]
        E=1e6*(a.fit(z['phase'])/a.fit(np.interp(a.tau,a.t,x['phase']))-1)
        J=np.sum(z['J'][6000::100]>.1)
        H=np.median(z['energies'][60:,1])/z['total']
        if j:print('passes scalar, worst, matched, chirality, E100',rms(S[:401])<=.1*initial,O<{2:5,3:8}[n],abs(E-{2:1.3636648849568722,3:3.1691387330501364}[n])<=1,J>=20,H>.5)
if __name__=='__main__':
    for n in (2,3):compare(n,'--check' in sys.argv)
