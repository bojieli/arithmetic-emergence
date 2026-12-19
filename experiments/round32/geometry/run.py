"""Two-frequency ranging and winding/energy recovery on a semidiscrete line."""
from math import erfc,sin,sqrt,tau,pi,exp,log,ceil
from cmath import exp as cis
from pathlib import Path
import tempfile,subprocess,random,statistics,json
root=Path(__file__).resolve().parent
m=16
C=[1.3+(2*m*m*sin(pi*r/(12*m*m)))**2 for r in range(6)]
lengths=[.375,.625,.875]
def omega(k):return sqrt(1.3+(2*m*sin(k/(2*m)))**2)
def slow(k):return omega(k)/(m*sin(k/m))
def pulse(k0,n=120,step=.5):
    # Sum exact right-moving Fourier modes and time-integrate the intensity.
    ks=[k0+i*.3/n for i in range(-n,n+1)]
    weights=[exp(-.5*((k-k0)/.05)**2) for k in ks]
    sk=sum(a*a*slow(k)**2 for a,k in zip(weights,ks))/sum(a*a*slow(k) for a,k in zip(weights,ks))
    def centroid(L):
        modes=[a*cis(1j*(k*L+omega(k)*250)) for k,a in zip(ks,weights)]
        factors=[cis(-1j*omega(k)*step) for k in ks]
        top=bottom=0.
        for i in range(round(500/step)+1):
            level=abs(sum(modes))**2
            top+=(i*step-250)*level
            bottom+=level
            modes=[a*b for a,b in zip(modes,factors)]
        return top/bottom
    zero=centroid(0)
    return dict(k=k0,omega=omega(k0),narrow=slow(k0),effective=sk,delays=[centroid(L)-zero for L in lengths])
def infer(f,x,p,L,b):
    best=None
    for j in range(-2,3):
        q=(p-b*f+j*tau)/L
        for r,c in enumerate(C):
            w2=c-.1*log(x*x)
            predicted=sqrt(w2+q*q)
            E=x*x*predicted/sqrt(w2)*(w2+.05)
            z=(abs(f-predicted),r,E,q)
            if best is None or z<best:best=z
    return best

def metrics(observations,probes,mode,b,st,sp,drift=0):
    rng=random.Random(61243)
    def stats(x):return [statistics.median(x),sorted(x)[ceil(.95*len(x))-1],max(x)]
    lengths_err=[];offsets=[];energies=[];hits=0
    for k,v,A,L,peak,rate,aligned,offset,E,dr in observations:
        for _ in range(30 if st or sp else 1):
            a,y=[z['delays'][lengths.index(L)]+b+rng.gauss(0,st) for z in probes]
            y+=drift
            first,second=[z['narrow' if mode=='carrier' else 'effective'] for z in probes]
            D=(a-y)/(first-second)
            beta=a-first*D
            if mode=='oracle':D,beta=L,b
            if mode=='single':D,beta=a/first,0
            if mode=='unadjusted':beta=0
            if mode=='spacing_only':beta=b
            if mode=='clock_only':D=L
            f=rate+rng.gauss(0,2*sqrt(2)*sp)
            x=peak*exp(rng.gauss(0,sp))
            p=(offset if b else aligned)+rng.gauss(0,sqrt(2)*sp)
            err,r,energy,q=infer(f,x,p,D,beta)
            hits+=r==abs(k)
            lengths_err.append(abs(D/L-1))
            offsets.append(abs(beta-b))
            energies.append(abs(energy/E-1))
    return dict(mode=mode,offset=b,delay_sd=st,phase_sd=sp,channel_drift=drift,n=len(energies),
                hits=hits,spacing=stats(lengths_err),clock=stats(offsets),energy=stats(energies))
def main():
    with tempfile.TemporaryDirectory() as td:
        exe=Path(td)/'field'
        subprocess.run(['c++','-O3','-std=c++17',str(root/'field.cpp'),'-o',str(exe)],check=True)
        obs=[list(map(float,line.split())) for line in subprocess.check_output([exe],text=True).splitlines()]
    assert len(obs)==135
    probes=[pulse(k) for k in (.7,3.)]
    fine=[pulse(k,240,.25) for k in (.7,3.)]
    check=max(abs(x-y) for a,b in zip(probes,fine) for x,y in zip(a['delays'],b['delays']))
    assert check<1e-8
    rows=[metrics(obs,probes,mode,b,st,sp) for b in (0,.125) for mode in ('oracle','single','carrier','two','unadjusted','spacing_only','clock_only') for st,sp in [(0,0),(.001,.001),(.005,.001),(.01,.01)]]
    for drift in (.001,.01,.05):
        rows.append(metrics(obs,probes,'two',.125,.001,.001,drift))
    assert all(r['hits']==135 and r['spacing'][2]<1e-9 for r in rows if r['mode']=='two' and r['delay_sd']==0)
    # Unseen spacings use the same calibration with no location-specific fitting.
    by_spacing=[dict(L=L,**metrics([r for r in obs if r[3]==L],probes,'two',.125,.005,.001)) for L in lengths]
    # Third independent detector channel checks the two-delay assumption.
    third=pulse(1.4)
    w=(third['effective']-probes[1]['effective'])/(probes[0]['effective']-probes[1]['effective'])
    def power(bias):
        sd=.001*sqrt(1+w*w+(1-w)**2)
        def tail(z):return .5*erfc(z/sqrt(2))
        z=bias*(1-w)/sd
        return dict(bias=bias,sd=sd,flag=tail(3-z)+tail(3+z))
    diagnostic=dict(third=third,weight=w,max_residual=max(abs(t-w*x-(1-w)*y) for x,y,t in zip(probes[0]['delays'],probes[1]['delays'],third['delays'])),rates=[power(b) for b in (0,.001,.01,.05)])
    result=dict(diagnostic=diagnostic,by_spacing=by_spacing,probes=probes,integration_check=check,max_drift=max(abs(r[-1]) for r in obs),rows=rows,observations=obs)
    (root/'results.json').write_text(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':main()
