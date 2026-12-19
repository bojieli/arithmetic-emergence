import hashlib,csv,sys
from pathlib import Path
import numpy as np
D=int(sys.argv[1])
folder=Path('far' if D==300 else '.')
mod=Path('../far' if D==300 else '../tide')
z=np.load(mod/'neutral.npz')['s'][400:1081]
y=z[:,:,1]/z[:,:,0]
def rms(x):return np.sqrt(np.mean(abs(x)**2))
for k in ('mirror','cut'):
 a=[]
 for j in (0,1,2,-2,-1):
    with np.load(folder/'data'/f'w_b_{D}_{j}_{k}_2_0.05_1100.npz') as f:
        a.append(f['boost_64_2']/f['boost_64_0'])
 err=np.array(a)-y
 print(k,'unaveraged, averaged and RMS shape and residual power per shift index')
 for r in (slice(2),2):
    p=err[:,:,r];q=y[:,r];power=(abs(np.fft.fft(p,axis=0))**2).reshape(5,-1).sum(axis=1)
    print(r,rms(p)/rms(q),rms(p.mean(axis=0))/rms(q),rms(q),power/power.sum())
