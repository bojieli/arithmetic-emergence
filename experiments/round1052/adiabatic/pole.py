from normalize import *
from scipy.optimize import brentq
f=matrix('414')
def g(x):
    z=f(x)
    print(x,*z,flush=True)
    return (1/z[0]).real
print('crossing',brentq(g,.00060,.001,xtol=1e-10))
