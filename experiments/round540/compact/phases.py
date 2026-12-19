import numpy as np,sys
from pathlib import Path
D=int(sys.argv[1])
root=Path('far' if D==300 else '.')
src=Path('../far' if D==300 else '../tide')
rms=lambda a:np.sqrt(np.mean(abs(a)**2))
for k,f in [('mirror','full'),('cut','taper')]:
 x=[];y=[]
 for j in (0,1,2,-2,-1):
    a=np.load(root/'data'/f'b_{D}_{j}_{k}_2_0.05_1100.npz')
    b=np.load(src/f'{f}_102_{j%5}.npz')
    x.append(a['phi'])
    y.append(b['z'])
 X=np.array(x)-np.mean(x,axis=0); Y=np.array(y)-np.mean(y,axis=0)
 print(k,'time window, RMS micro-radians observed and predicted, residual, error relative to observed, normalized dot')
 for lo,hi in [(0,400),(400,800),(800,1100),(0,1100)]:
    p=X[:,lo:hi+1];q=Y[:,lo:hi+1]
    print(lo,hi,*np.round([1e6*rms(p),1e6*rms(q),1e6*rms(p-q),rms(p-q)/rms(p),np.mean(p*q)/(rms(p)*rms(q))],7))
