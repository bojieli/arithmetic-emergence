from analyze import *
from laws import dirs,A
def proj(z,m):
 l,Q=np.linalg.eigh(block('n',z))
 c=Q[:,abs(np.sqrt(abs(l))-m)<1e-5]
 return c@c.conj().T
m=.81765
p=proj(1,m)
q=proj(2,.415627)
for tag in ['npair','nsel','fine']:
    dt=.05 if tag=='fine' else .1
    n=25000 if dt==.05 else 50000
    channels=3 if dt==.05 else 2
    tstep=50000/n
    data=np.memmap(tag+'.raw',mode='r',dtype='f',shape=(2*n,125,channels,3))[n:]
    w=np.hanning(n);w/=np.sqrt((w*w).mean())
    yz=np.arange(5)
    def zfield(z,r,k,P):
        v=data[:,:,r,k].reshape(n,25,5)@(np.exp(-2j*np.pi*z*yz/5)/5)
        return v@P.T
    Y=dirs['pair' if tag=='fine' else tag[1:]]@A[:,::5]
    Y2=Y.conj()**2@p.T
    carrier=zfield(2,0,0,q)
    d=carrier.conj()**2@p.T
    second=zfield(1,0,0,p)
    def norm(t):
        return (abs(t)**2).mean(axis=-1)
    def avg(t):
        return np.mean(t*w*w)
    corr=abs(avg((second*d.conj()).mean(axis=1)))**2/(avg(norm(second))*avg(norm(d)))
    print(tag,'bare',norm(Y2),'dynamic',avg(norm(d))/avg(norm(carrier)**2),'alignment^2',corr)
    def spec(z,r,k,P):
        return ifft(zfield(z,r,k,P)*w[:,None],axis=0)
    f=2*np.pi*np.fft.fftfreq(n,tstep)
    fc=2*np.arcsin(m*dt/2)/dt
    def band(D,S):
        return abs(np.vdot(D,S))**2/np.vdot(D,D).real/np.vdot(S,S).real
    dd=ifft(d*w[:,None],axis=0)
    print('vacuum threshold',fc,'source fractional high',norm(dd)[f<-fc].sum()/norm(dd).sum())
    for r in range(1,channels):
        v=spec(1,r,1,p)
        g=spec(1,r,2,p)
        power=-8*np.pi*(v.conj()*g).mean(1).real
        print('radius',[10,150,400][r],'total abovevac belowvac')
        print(power.sum(),power[f<-fc].sum(),power[f>=-fc].sum())
        c=spec(2,r,1,q)
        h=spec(2,r,2,q)
        power=-8*np.pi*(c.conj()*h).mean(1).real
        print('carrier total abovevac belowvac')
        edge=2*np.arcsin(.41562693777745*dt/2)/dt
        print(power.sum(),power[f>edge].sum(),power[f<=edge].sum())
    from scipy.signal import find_peaks
    core=norm(ifft(carrier*w[:,None],axis=0))
    peaks=find_peaks(core,distance=2)[0]
    good=peaks[(f[peaks]>.407)&(f[peaks]<.4085)]
    candidates=f[good[np.argsort(-core[good])][:2]]
    low=f[(core*((f>.404)&(f<.405))).argmax()]
    freq=3*candidates-low
    v=spec(1,channels-1,1,p)
    g=spec(1,channels-1,2,p)
    power=-8*np.pi*(v.conj()*g).mean(1).real
    best=-f[(power*(f<-fc)).argmax()]
    window=np.any(abs(f[:,None]+freq)<.00025,axis=1)
    print('carrier',candidates,'low',low,'predicted',freq,'best',best,'fraction',power[window&(f<-fc)].sum()/power[f<-fc].sum())
