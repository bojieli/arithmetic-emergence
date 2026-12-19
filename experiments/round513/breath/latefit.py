from fit import *
import glob
def rate(x):
    y=np.r_[0,np.cumsum((x[1:]+x[:-1])/2)]
    slope=np.arange(-50,51)
    return np.correlate(y,slope,'same')/(slope@slope)
def panel(f,amp,df,lo,hi):
    T,B,phi,ra=fit(amp,lo,hi)
    y=rate(df)
    Td,C,psi,rd=fit(y,lo,hi)
    t=np.arange(lo,hi+1)
    X=np.stack([np.ones(len(t)),(t-t.mean())/np.ptp(t),np.cos(2*np.pi*t/T),np.sin(2*np.pi*t/T)],axis=1)
    z=np.linalg.lstsq(X,y[t],rcond=None)[0]
    print(f,lo,hi,*['%.7g'%q for q in [T,B,phi,ra,Td,C,psi,rd,np.linalg.norm(z[2:])/B,np.angle(np.exp(1j*(np.arctan2(z[3],z[2])-phi))) ]])
if __name__=="__main__":
 for f in sorted(glob.glob('*_0.npz')):
    d=np.load(f)
    if '2400' in f:panel(f,d['a'],d['d'],100,2100)
    else:
        panel(f,d['a'],d['d'],100,6400)
        panel(f,d['a'],d['d'],1000,6000)
        if f.endswith('1_0.05_400_6500_0.npz'):
            a,b=[np.load(f[:-5]+e+'.npz') for e in ['0.001','-0.001']]
            panel(f+'pair',(a['A']-b['A'])/.002/d['A'],(a['F']-b['F'])/.002/d['F'],100,6400)
