from pathlib import Path
import sys
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.signal import butter,sosfiltfilt
from scalar import initial
sys.path.insert(0,'../../round1114/transfer')
import receiver as a
sys.path.insert(0,'../../round1117/tilt')
from audit import read,worst
ref=Path('../../round1123/timestep/compact/rest' if '--reference' in sys.argv else '../../round1116/timestep/compact/fullrest')
mov=Path('compact/axial5')
v=.5
a.s=np.sqrt(1-v*v)
a.tau=a.t*a.s
def band(p,h):
    bp=butter(4,[1.5*a.m,2.5*a.m],fs=2*np.pi/h,btype='bandpass',output='sos')
    return np.std(sosfiltfilt(bp,np.diff(p)/(a.m*h))[2100:7900])*1e6
def inspect(path,s,v):
    z=a.wave(path)
    assert z['params'][3]==v
    print(path,z['params'])
    p=read(path)
    assert np.max(abs(p-z['phase']))<1e-8
    Q=abs(z['q'])
    ratio=Q[2000:].min()/Q[0]
    j=np.sum(z['J'][6000::100]>.1)
    e=np.median(z['energies'][60:,1])/z['total']
    print('min relative Q, J passes, E fraction, band ppm',ratio,j,e,band(p,s))
    print('gates',ratio>=.05,j>=20,e>.5)
    return z,p
z,q=inspect(mov,a.s,v)
if not ref.with_suffix('.npz').exists():
    print('pending rest')
    sys.exit(1)
x,p=inspect(ref,1.,0.)
a.comparison(ref,mov)
age=a.inverse(p,q)
print('independent worst',worst((age-a.tau)[2000:],a.s))
print('max absolute age, endpoint',abs(age-a.tau).max(),(age-a.tau)[-1])
interp=lambda u:CubicSpline(a.t,u)(a.tau)
rms=lambda u:np.mean(abs(u)**2)**.5
S=z['mean']-interp(x['mean'])
Q=z['q']-interp(x['q'])
P=(q-interp(p))/a.m
for w in [slice(0,401),slice(2000,None)]:
    print(w,'scalar RMS, fundamental relative RMS, phase/m RMS',rms(S[w]),rms(Q[w])/rms(interp(x['q'])[w]),rms(P[w]))
s=a.tau[:401]
pred=initial(v,s)
fine=initial(v,s,.025,80)
print('scalar rel RMS, peak quadrature difference',rms(S[:401]-pred)/rms(S[:401]),max(abs(pred-fine)))
for u in [S[:401],pred]:
    print('min @t, max @t',u.min(),u.argmin(),u.max(),u.argmax())
from transfer import allcurves
for out in allcurves():
    expected=a.inverse(p,out)
    i,j=a.windows(expected)[1:3]
    print('at forecast interval',i,j,1e6*((age[j]-age[i])/(a.tau[j]-a.tau[i])-1))
    print('worst interval forecast error',worst((age-expected)[2000:],a.s))
    print('RMS phase/m and endpoint error',rms((q-out)[2000:])/a.m,(q-out)[-1]/a.m)
if '--reference' in sys.argv:
    r=a.wave(Path('../../round1116/timestep/compact/fullrest'))
    age2=a.inverse(r['phase'],q)
    print('reference change nominal max component differences',abs(r['nominal']-x['nominal']).max(axis=0))
    print('reference change phase max, absolute inverse max, worst ppm',abs(p-r['phase']).max(),abs(age-age2).max(),worst((age-age2)[2000:],a.s))
