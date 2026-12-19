from paired import *
from scipy.integrate import cumulative_trapezoid as integ
def g(q,dt):
    w={'W':.407,'M':.394591845,'P':.394591845,'414':.414}[q]
    x=w*dt/2
    return x/np.sqrt(1-x*x)/np.arcsin(x)-1
def probe(q,w):
    t,b=pulse(w)
    B=integ(b,initial=0)*1e6
    truth,even=measured(q,w)
    truth=truth[:len(b)]
    d=forecast(q,w,True)
    k=min(len(truth),len(d));sel=slice(380,w+380+1)
    e=truth[:k]-d[:k]
    u=B[:k,None]*g(q,.0625)
    rms=lambda z:np.sqrt(np.mean(z[sel]**2,0))
    proj=lambda z:(z[sel].T@B[sel])/(B[sel]@B[sel])*1e6
    print(q,w,'step ppm',g(q,.0625)*1e6,'residual ppm',proj(e),'diff RMS',rms(e),'step-adjusted diff',rms(e-u),'forecast',rms(d+g(q,.0625)*B[:,None]),'late',summary(w,d+g(q,.0625)*B[:,None])[2:4])
    if w!=2880:return
    key=dict(W='l',M='m',P='p').get(q,q)
    path='../../round1051/step/'
    if not Path(path+key+'_2880_-1.npz').exists():return
    a,c=[np.load(path+f'{key}_2880_{s}.npz')['e']*1e6 for s in [1,-1]]
    fine=(a-c)[:k]/2
    e=fine-truth[:k]
    du=B[:k,None]*(g(q,.04)-g(q,.0625))
    print(q,'step diff ppm',1e6*(g(q,.04)-g(q,.0625)),'measured',proj(e),'diff RMS',rms(e),'adjusted',rms(e-du))
if __name__=='__main__':
    for q in ['W','M','P','414']:
        for w in (1440,2880):
            if Path(f'norm_{q}_12800.npz').exists():probe(q,w)
