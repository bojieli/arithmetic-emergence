"""Retrospective formula tests for finite probe radius and k=2 back-reaction."""
from score import *
from scipy.special import erf
from scipy.signal import periodogram
h=(1-np.cos(4*np.pi/5))/(4*m*m)
g2=(1+h/2)/(4-h)
g=h/2+(2+h)*g2
def variants(a,r):
    y=100*m*m*a*a/(1-r)
    u=y.copy()
    for _ in range(25):u=y*np.exp(u)*np.sqrt(np.pi)*erf(np.sqrt(u))/(2*np.sqrt(u))
    assert np.max(u)<1. and abs(u*np.exp(-u)/(np.sqrt(np.pi)*erf(np.sqrt(u))/(2*np.sqrt(u)))-y).max()<1e-10
    pp=(3-u)*u/(2*100*m*m)
    simple=1.5*a*a/(1-r)
    return np.c_[r+simple,r+pp,np.sqrt(r*r+2*pp),np.sqrt(r*r+g*a*a+2*simple),np.sqrt(r*r+g*a*a+2*pp)]
def compare(n,ref=None):
    s,d,x=make(n,ref)
    _,q,r=raw(n)
    _,u,f=raw(ref or ('symr' if n in train else 'tr'))
    interp=lambda a:CubicSpline(np.arange(len(a)),a)(s)
    pred=variants(abs(q[2000:]),r[2000:])-variants(interp(abs(u)),interp(f))
    print(n,'kinematic target, model (means, ppm)',d[-1,0]-d[0,0],np.round(1e6*np.r_[np.diff(d[:,0]).mean()/np.diff(s).mean(),x[:,0].mean(),pred.mean(0)],3))
    scores=[]
    for j,name in enumerate(['gauss','off','sqrt','quart','both']):
        F=d[:,0]-integrate(pred[:,j],s,initial=0)
        scores.append(measure(s,F))
    np.testing.assert_allclose(scores[0],measure(s,d@np.array([1,-1,0,0,-1.5,0])),atol=1e-6)
    print(n,'gauss off sqrt quart both',np.round(np.array(scores),2))
    # adjacent phase beating and per-step explanation
    for label,F in [('raw',d[:,0]),('gauss',d[:,0]-integrate(pred[:,0],s,initial=0))]:
        rate=np.diff(F)/np.diff(s)
        w,p=periodogram(rate,fs=2*np.pi/(s[1]-s[0]),scaling='spectrum',window='hann')
        use=w>.25
        print(n,label,'dominant fast peak omega, rms above .25',w[use][p[use].argmax()],np.sqrt(p[use].sum()/1.5)*1e6)
if __name__=='__main__':
    print('h,g2,g',h,g2,g)
    for name in train+test:compare(name)
    for name,r in [('moving','rest'),('timem','timer'),('finem','finer'),('widem','wider'),('match','rest'),('timematch','timer'),('widematch','wider')]:
        compare(name,r)
