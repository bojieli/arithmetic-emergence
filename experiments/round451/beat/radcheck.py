import numpy as np, glob
def peaks(x,dt,kind='Q'):
    n=131072
    freq=np.fft.fftfreq(n,dt)*2*np.pi
    val=abs(np.fft.fft((x-x.mean())*np.hanning(len(x)),n))/len(x)*2
    if kind=='Q':val[freq<=0]=0
    loc=np.where((val>=np.roll(val,-1))&(val>np.roll(val,1)))[0]
    rank=loc[np.argsort(-val[loc])]
    if kind=='Q':
        return [round(float(2*np.pi/freq[rank[0]]),2),round(float(val[rank[0]]*2),3),round(float(np.max(val[freq>np.pi/10],initial=0)*2),4)]
    return [(round(float(freq[i]),6),round(float(val[i]),5)) for i in rank[:3]]
for f in sorted(glob.glob('obs*.npz')):
    d=np.load(f)
    dt=d['t'][1]
    step=round(10/dt)
    print(f,peaks(d['Q'],dt),peaks(d['Q'][::step],10)[:2],*[peaks(m,dt,'c') for m in d['modes']])
