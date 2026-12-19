from invert import *
import json
rng=np.random.default_rng(554)
f=np.load('../compact/blind.npz')
blind=f['s'],f['y']
secret=json.loads(Path('../compact/sealed.json').read_text())
a=complex(secret['real'],secret['imag'])
# Reproduce matched R88 rate with independent scorer.
import sys
sys.path.append('../compact')
from redact import score,get,r
import redact
redact.root=Path("../compact/data")
yb=np.array([score(v) for v in get('')])[:,r==88].ravel()
data={'half':.5,'.36+.48j':.36+.48j,'.6-.8j':.6-.8j,'i1':.5+.5j,'single':.5,'mix':-.25,'opposite':0}
for reader in [empirical,projected]:
    c=Calibration(reader)
    print(reader.__name__,'intercept L By Q',c.c.mean(),c.L.mean(),c.by,c.q)
    print('case, actual mean, method, |amplitude error vs common component|, estimated intercept, error vs true zero')
    for k,u in data.items():
        if reader==empirical and k not in ['half','i1']:continue
        s,y=reader(k)
        for name,b in c.est(s,y).items():
            v=y.mean()-c.bias(b)
            print(k, y.mean(), name, abs(b-u), v,v-c.c.mean())
    for name,b in c.est(*blind).items():
        u=yb.mean()-c.bias(b)
        print('blind',yb.mean(),name, abs(b-a),u,u-c.c.mean(),u-Calibration(empirical).c.mean())
    p,P=reader('mirror');m,M=reader('minus');h,H=reader('half')
    c.c=-.5*P+M/6+4*H/3
    c.z=-.5*p+m/6+4*h/3
    c.q=((P+M)/2-c.c).mean()
    c.imag=reader('ii')[0][:,:,0]-c.z[:,:,0]
    for name,b in c.est(*blind).items():
        print('without zero',name,b,c.c.mean(),c.c.mean()+c.bias(b)-yb.mean(),yb.mean()-c.bias(b)-Calibration(empirical).c.mean())
c=Calibration(empirical)
d=harmonic(c.template); g=harmonic(c.L)
s,y=blind
base=c.est(s,y)
for name,scale,sigmas in [('shape',1/np.sqrt(5*np.vdot(d,d).real),[1e-6,1e-5,1e-4,1e-3]),('timing',1/(np.sqrt(5)*abs(g)),[.0001,.001,.01,.1])]:
    print('complex amplitude RMS condition',name,scale)
    for sigma in sigmas:
        noise=sigma*scale*(rng.normal(size=100000)+1j*rng.normal(size=100000))/np.sqrt(2)
        b=base[name]+noise
        print(sigma,'noise only rms',rms(noise),rms(c.bias(b)-c.bias(base[name])))
