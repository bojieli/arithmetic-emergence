from base import *
from math import remainder,exp
def designs():
    values=[0,.31,.59,.76,-.59]
    grid=[(4,s,p,'grid') for s in values for p in values]
    swapped=[(4,s,p,'swapped') for s,p in [(0,0),(0,.59),(.59,0),(.59,.59),(.76,-.59),(.31,.76),(.76,.31)]]
    fine=[(8,s,p,'fine') for s,p in [(0,0),(.59,.59),(.76,-.59),(.31,.76)]]
    return grid+swapped+[(4,.31,.59,'blank')]+fine
def initial(c,z,source):
    h=.2/c['n'];X=c['M'];W=c['W']
    def envelope(x):
        u=abs(remainder(h*x-(c['bx'] if source else 0),h*X))/c['sx']
        taper=1 if u<=2 else 0 if u>=3 else .5+.5*cos(pi*(u-2))
        return taper*exp(-.5*u*u)*z['cell'][x%5]
    def longitudinal(w):
        v=remainder(h*w-(c['bw'] if source else 0),h*W)
        return exp(-.5*(v/c['width'])**2)*cmath.exp(1j*v*z['q'])
    x=list(map(envelope,range(X)));w=list(map(longitudinal,range(W)))
    def energy(v,d):return sum(abs(a-b)**2 for a,b in zip(v,v[d:]+v[:d]))/sum(abs(t)**2 for t in v)
    def symbol(d):
        y=sum(2*(1-cos(tau*z['r']*(j%5)*d/5))*v*v for j,v in enumerate(x))/sum(t*t for t in x)
        return energy(x,d)+energy(w,d)+y
    a,b,l=[symbol(d) for d in (1,4,5)]
    k=K/c['n']**2;H=1+K-k
    return k*(.8*a+.2*b)/(k*a+H*l)
def create(td):
    z=calibrator(td);out=[]
    for i,(n,s,p,g) in enumerate(designs()):
        c=setup(n,p,group=g,source=0. if g=='blank' else .03,swapped=g=='swapped')
        j=int(c['swapped'])
        c.update(index=i,probe=j,source_beta=s,sv=s*speed(n),bw=(p-s)*speed(n)*.4*c['T'])
        c['modes']=[z.calibrate(c if a==j else dict(c,v=c['sv']),a+1) for a in [0,1]]
        c['eta']=[initial(c,c['modes'][a],a!=j) for a in [j,1-j]]
        c['plane']=[c['modes'][a]['ratio']/c['modes'][a]['full'] for a in [j,1-j]]
        print(i,n,s,p,c['eta'][0]*c['eta'][1],flush=True)
        out.append(c)
    z.p.stdin.close();assert z.p.wait()==0
    return out
if __name__=='__main__':
    with tempfile.TemporaryDirectory() as td:cases=create(td)
    if '--verify' in sys.argv:
        saved=json.loads(Path('schedule.json').read_text())
        assert len(saved)==len(cases)
        for c,d in zip(cases,saved):
            for k in ('eta','plane'):assert max(abs(x-y) for x,y in zip(c[k],d[k]))<1e-7
            for x,y in zip(c['modes'],d['modes']):assert abs(x['q']-y['q'])<1e-7
    else:Path('schedule.json').write_text(json.dumps(cases,indent=2,allow_nan=False)+'\n')
