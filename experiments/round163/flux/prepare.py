from base import *
from math import exp
from functools import lru_cache
def designs():
 for n,swap in [(4,False),(4,True),(2,False),(8,False)]:
    yield n,swap,10.,0.,1,0,'base','rest'
    if n==4 and not swap:
        for ofs in [-14,14]:yield n,swap,10.,0.,1,ofs,'base','offset'
        for model in ('energy','blend'):
            for q in (.22,.47,.71):
                for ofs in (0,14,-14):
                    for j in (1,0,-1):yield n,swap,10.,q,j,ofs,model,'primary'
            for q in (.22,.47,.71):
                for j in (.6,-.4):yield n,swap,10.,q,j,14,model,'fractional'
            for width in (7.,13.):
                for q in (0.,.47,.71):
                    for j in ([1,0] if q else [1]):yield n,swap,width,q,j,14,model,'width'
        yield n,swap,10.,.47,1,14,'blank','blank'
    else:
        for model in ('energy','blend'):
            for q in (.34,.71):
                for j in (-1,0,1):yield n,swap,10.,q,j,14,model,'swapped' if swap else ('coarse' if n==2 else 'fine')
def realspace(c,z,j,width):
    h=.2/c['n'];X=c['M'];W=c['W']
    def env(x):
        u=abs(h*x)/c['sx'];taper=1 if u<=2 else 0 if u>=3 else .5+.5*cos(pi*(u-2))
        return taper*exp(-.5*u*u)*z['cell'][x%5]
    def long(w):
        v=h*w;t=cmath.exp(1j*v*z['q'])
        return exp(-.5*(v/width)**2)*(sqrt((1+j)/2)*t+1j*sqrt((1-j)/2)*t.conjugate())
    x=[env(i) for i in range(-X//2,X//2)];w=[long(i) for i in range(-W//2,W//2)]
    nx=sum(v*v for v in x);nw=sum(abs(v)**2 for v in w)
    def energy(v,d):return sum(abs(a-b)**2 for a,b in zip(v,v[d:]+v[:d]))
    def symbol(d):
        y=sum(2*(1-cos(tau*z['r']*(j%5)*d/5))*v*v for j,v in enumerate(x))
        return (energy(x,d)+y)*nw+energy(w,d)*nx
    a,b,l=[symbol(d) for d in (1,4,5)]
    k=K/c['n']**2;H=1+K-k
    P=nx*sum((((w[(i+5)%W]-w[(i-5)%W])*.5*c['n']).conjugate()*w[i]*complex(*z['prev'])).real/h for i in range(W))
    return dict(norm=nx*nw,blend=k*(.8*a+.2*b),full=k*a+H*l,action=nx*nw*z['prev'][1]/h,P=P)
def mode(r,n,q):return dict(wave(5,r,n,q),cell=profile(5,r,n)[0])
def create(td):
    exe=td+'/energy'
    subprocess.run(['c++','-std=c++17','-O3','branch.cpp','-o',exe],check=True)
    proc=subprocess.Popen([exe],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
    print(K,*f,file=proc.stdin,flush=True)
    @lru_cache(None)
    def spectral(n,r,width,q):
        t=mode(r,n,q)
        print(n,r,800*n,800*n,5.5,width,q,*t['prev'],*t['cell'],file=proc.stdin,flush=True)
        return list(map(float,proc.stdout.readline().split()))
    out=[];controls={}
    for i,(n,swap,width,q,j,ofs,model,group) in enumerate(designs()):
        c=setup(n,0,group=group,swapped=swap)
        b=int(swap);r=2-b
        c.update(index=i,probe=b,sv=0.,bw=ofs,current=j,model=model,sw=width,q=q,source_beta=0)
        c['modes']=[mode(a+1,n,0 if a==b else q) for a in (0,1)]
        z=c['modes'][1-b]
        u=realspace(c,z,j,width)
        y=realspace(c,c['modes'][b],1,10.)
        norm0,L,E,A,N=spectral(n,r,width,q)
        error=max(abs(norm0/u['norm']-1),abs(L/u['full']-1),abs(A/u['action']-1))
        assert error<1e-8,(error,n,r,width,q)
        u.update(energy=E,negative=N)
        if group=='rest':controls[n,swap]=u
        scale=1 if model=='base' else 0 if model=='blank' else sqrt(controls[n,swap][model]/u[model])
        c.update(source=.03*scale,initial={k:a*(.03*scale)**2 for k,a in u.items()},error=error,
          eta=u['blend']/u['full']*y['blend']/y['full'],negative=N/E)
        print(i,n,group,q,j,ofs,model,c['source'],c['eta'],error,flush=True)
        out.append(c)
    proc.stdin.close();assert proc.wait()==0
    return out
if __name__=='__main__':
    with tempfile.TemporaryDirectory() as td:cases=create(td)
    if '--verify' in sys.argv:
        old=json.loads(Path('schedule.json').read_text())
        assert len(old)==len(cases)
        for a,b in zip(cases,old):
            assert all(abs(x-b['initial'][k])<1e-8*max(1,abs(x)) for k,x in a['initial'].items())
            assert abs(a['source']-b['source'])<1e-8
    else:Path('schedule.json').write_text(json.dumps(cases,indent=2,allow_nan=False)+'\n')
