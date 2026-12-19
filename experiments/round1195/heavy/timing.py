"""Decompose signed age errors on indicated pairs, including a second maximum search."""
import numpy as np
from scipy.interpolate import PchipInterpolator
from pathlib import Path
import sys
sys.path.insert(0,'../../round1117/tilt')
from audit import worst
def phase(z):
    d=np.load(z+'-modes.npz')['nominal']
    q=d[:,5]+1j*d[:,6]
    return np.r_[0.,np.cumsum(np.angle(q[:-1]*np.conj(q[1:])))]
r=phase('../../round1148/space/compact/rest')
t=np.arange(len(r));s=np.sqrt(.8)
for p in ['../../round1174/heavy/','../../round1182/heavy/','../../round1185/heavy/','']:
    q=phase(p+'compact/heavy')
    y=PchipInterpolator(r,t,extrapolate=False)(q)
    d=y-s*t
    print(p,'independent worst',worst(d[2000:],s))
    for i,j in [(2000,8000),(2000,2317),(2317,3485),(3485,8000),(2317,5967),(5624,6743)]:
        print(i,j,d[i],d[j],d[j]-d[i],(d[j]-d[i])/(s*(j-i))*1e6)
