import numpy as np
from pathlib import Path
def load(prefix):
    return np.stack([np.load(prefix+str(j)+'.npz')['net'] for j in range(5)])
def stats(name,y):
    print(name,'R88 mean',y[:,1].mean(),'sd',y[:,1].std(),'by shift',y[:,1],'other shell means',y.mean(0)[::2])
ii,i1=load('common_'),load('mixed_')
p=load('../../round540/tide/wide_140_')
n=load('../../round544/tide/amp_-1.0_140_')
z=load('../../round544/tide/amp_0.0_140_')
o=load('../../round547/tide/opposite_')
c=(p+n-2*o)/4
stats('ii',ii)
stats('i1',i1)
stats('real cross',c)
stats('phase contrast',(ii+p)/2-i1)
stats('difference',(ii+p)/2-i1-c)
if Path('negative_4.npz').exists():
    m=load('negative_')
    stats('-i',m)
    stats('phase average',(m+ii+p+n)/4)
    stats('quadrature average minus real',(m+ii-p-n)/2)
    stats('wave-free exterior',z)
    stats('phase average minus zero',(m+ii+p+n)/4-z)
