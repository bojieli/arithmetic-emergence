from study import *
from scipy.integrate import cumulative_trapezoid as integ
for r in cases:
    for q in 'lmp':
        a,x=load(r,q,'high',1)
        y,u=lookup(build_table(a),phase(x)).T
        v=x.reshape(-1,25,5)@carrier
        h=np.linalg.norm(v,axis=1)/(1+x.mean(1))-u
        def ageix(ix,s):
            return .046e6*integ(s[ix],y[ix],initial=0)
        def err(ix,s):
            return ageix(ix,s)-ageix(np.arange(len(y)),s)[ix]
        t=np.arange(len(y))
        f=np.fft.rfftfreq(len(y))
        A=np.fft.rfft(h)
        for kind in ['alternate','4','5']:
            ix=schedule(x,kind,1069)
            d=err(ix,h)
            def band(k):return np.fft.irfft(A*(abs(f-k)<.01),n=len(y))
            part=band(.25)+band(.125)+band(.375)+band(.5)
            a1=err(ix,part)
            rms=lambda z:np.mean(z*z)**.5
            print(r,q,kind,'max spectrum >.06',round(f[abs(A)*(f>.06)==max(abs(A)*(f>.06))][0],6),'rms residual total/spectral-nulls/other',np.round([rms(d),rms(a1),rms(d-a1)],4))
