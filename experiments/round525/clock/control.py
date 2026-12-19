from assess import *
from pathlib import Path
for f in sorted(Path('data').glob('*.npz')):
    if f.stem[:3] not in ('ran','mix'):continue
    y=np.load(f)['y']
    t=y[:,0]
    q=y[:,1]
    def result(L=200,w=.405,seed=None):
        h=np.hanning(L//2+1)*np.cos(w*(np.arange(0,L+1,2)-L//2))*8/L
        z=q
        if seed is not None:
            z=q*np.random.default_rng(seed).choice([-1,1],size=126)[(t//400).astype(int)]
        x=np.convolve(z,h)[:len(q)]
        s=scores(t,x,t,y[:,5])[3:]
        return int(s[:,-2].sum()),np.median(s[:,0])
    for L,w in [(200,.405),(200,.395),(200,.415),(100,.405),(400,.405)]:
        print(f.stem,L,w,*result(L,w))
    print(f.stem,'null',sum(result(seed=k)[0] for k in range(10)))
