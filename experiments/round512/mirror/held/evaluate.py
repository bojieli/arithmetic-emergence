from pathlib import Path
import numpy as np,csv
from scipy.integrate import cumulative_trapezoid
from functools import lru_cache
r=np.arange(52,115,4)
t=np.arange(900,1101)
d=(t-t.mean())/np.sum((t-t.mean())**2)
w=cumulative_trapezoid(np.eye(len(t)),t,axis=0,initial=0).T@d
def field(a,i,N,step):
    def D(l):
        return ((r+l)*a[f'm{i}_{N}_{l}']-(r-l)*a[f'm{i}_{N}_{-l}'])/(2*l)
    return (4*D(step)-D(2*step))/3
