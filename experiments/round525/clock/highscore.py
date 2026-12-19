from assess import *
from pathlib import Path
h=np.hanning(101)*np.cos(.405*(np.arange(101)*2-100))/25
for tag in ('random','high','both'):
    for seed in range(101,104):
        f=Path('data' if tag=='random' else 'test')/(tag+str(seed)+'.npz')
        y=np.load(f)['y']
        t=y[:,0]
        assert t[-1]==50000 and np.isfinite(y).all()
        v=t>=10000
        for j in (1,2,9):
            q=y[:,j]
            x=np.convolve(q,h)[:len(t)]
            e=y[:,5]
            s=scores(t,x,t,e)[3:]
            def rms(a):return np.sqrt(np.mean(a[v]**2))
            print(f.stem,j,*['%.6g'%a for a in [q[0],e[v].min()/18.242752486263,rms(q),rms(x),rms(x)/rms(q),np.median(s[:,0]),s[:,-2].sum(),(s[:,2]<1).sum()]])
