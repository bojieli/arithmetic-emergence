import sys
sys.path.insert(0,'../../round466/native')
from balance import start,coeff
from scipy.interpolate import CubicSpline
import numpy as np
from pathlib import Path
freq=np.round(np.arange(.3915,.40851,.0005),7)
R=np.arange(2,51,4)
lst=[]; good=[]
for w in freq:
    if not Path(f'tmp_{w}_4.npz').exists():start(.5,800 if w>.407 else 320,[w],4,'tmp')
    if not Path(f"tmp_{w}_4.npz").exists():continue
    good.append(w)
    d=np.load(f'tmp_{w}_4.npz')
    values=CubicSpline(d['r'],d['X'])(R)
    A=values@coeff(4).T
    lst.append(A[:,:,1:3]*R[:,None,None])
np.savez('templates.npz',freq=good,A=np.array(lst).reshape(len(good),65,2))
