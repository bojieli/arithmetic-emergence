import numpy as np,sys
from pathlib import Path
sys.path.insert(0,'../../round1027/rate')
from fitrate import record,indices
from scipy.integrate import cumulative_trapezoid as integ
def inputs(rad,wave):
    t=np.arange(2185)
    if rad in ('W','M','P'):
        q={'W':'l','M':'m','P':'p'}[rad]
        a=np.load(f'../../round1002/restore/loaded_{q}_0.0625.npz')['0.0']
        if wave=='zero':
            d=np.load(f'../../round1008/joint/loaded_{q}_0.0625.npz')
            b=.0031655*np.load('../../round1008/joint/drive.npz')['b'][t]
            return a,b,d['1.0'],d['-1.0']
        p='../../round1028/asymmetric/'if wave=='wide'else '../../round1027/rate/'
        a=np.vstack([a,np.load(p+'extra_'+q+'.npy')])
        d=np.load(p+q+'.npz')
        u=lambda x,w:np.sin(np.pi*np.clip((t-x)/w,0,1))**6
        b=.0031655*(u(240,760)-1.25*u(580,280) if wave=='wide' else u(240,560))
        return a,b,d['1'],d['-1']
    p=('../../round1036/extent/'if rad in ('96','200')else '../../round1034/new/')+rad
    d=np.load(p+'iso.npz');cl=d['cl']
    a=d['a'][:,cl]
    p1=np.load(p+wave+'1.npz')
    return a,p1['b'],p1['x'][:,cl],np.load(p+wave+'-1.npz')['x'][:,cl]
def actual(rad,wave):
    a,b,u,v=inputs(rad,wave)
    def obs(x,s):
        A,H,e=record(a,x,b*s,np.arange(len(b)))
        return np.stack([H[:,2],e])
    return b,np.stack([obs(u,1),obs(v,-1)])
def calc(b,d,cut=None):
    eta=float(d['eta']);n=int(d['n']);fr=d['fr'][:cut,:2]
    w=np.exp(-eta*np.arange(len(b)))
    spec=np.fft.rfft(b*w,n)
    signal=np.fft.irfft(fr.conj().T*spec[:len(fr)],n)[:,:len(b)]/w
    return integ(signal,initial=0,axis=-1)
def coeff(v):return (v[0]*v[1]).sum()/(v[0]**2).sum()
def rms(x):return np.sqrt(np.mean(x*x))
def score(rad,wave):
    q='414' if rad in ('96','200')else rad
    z=Path('freq_'+q+'_6400_0.0013.npz')
    b,X=actual(rad,wave)
    F=X.transpose(1,0,2)*1e6
    odd=(F[:,0]-F[:,1])/2
    even=F.mean(1)
    fam={s.split()[0]:float(s.split()[4])for s in Path('family.txt').read_text().splitlines()}
    side={s.split()[0]:float(s.split()[6])for s in Path('radiative.txt').read_text().splitlines() if float(s.split()[1])==.001}
    def out(name,c):
        e=F[1]-c*F[0]
        print(name,round(c,6),round(rms(e),2),round(abs(e[:,2096:2177].mean(1)).mean(),2))
    print(rad,wave,'oddRMS',rms(odd[1]),'evenRMS',rms(even[1]),'oddH',rms(odd[0]),'odd correlation',coeff(odd)*rms(odd[0])/rms(odd[1]))
    out('raw',0);out('fixed',-.046);out('family',fam[q]);out('slow',side[q]);out('oracle',coeff(F))
    def compare(name,p):
        print(name,'odd rms H error%, age error%, bias rms, c',round(100*rms(p[0]-odd[0])/rms(odd[0]),2),round(100*rms(p[1]-odd[1])/rms(odd[1]),2),round(rms(p[1]),2),round(coeff(p),6))
        out(name,coeff(p))
    if z.exists():
        d=np.load(z);p=calc(b,d)*1e6
        compare('freq',p)
        print('cut48',np.sqrt(np.mean((p-calc(b,d,49)*1e6)**2,1)))
    if wave=='wide'and Path('lin'+rad+'.npz').exists():
        d=np.load('lin'+rad+'.npz');p=d['pred']*1e6
        compare('tangent',p)
        print('even error',rms(d['even'][1]*1e6-even[1]))
if __name__=='__main__':
    for rad in ['414','96','200','412','W','M','P']:
        score(rad,'wide')
        if rad in ('W','M','P'):score(rad,'smooth')
        if rad not in ('M','96','200'):score(rad,'zero')
