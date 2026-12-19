from envelope import *
def schedule_cases():
    yield 4,0.,0,1,0,0.,'rest',0.,10.,0
    for m in (7,14,18,0):
        for chi,phase in ([(1,0),(0,1),(0,2)] if m else [(1,0)]):
            for sw in [10.,1.e20]:
                for beta in (0.,.64,-.64):
                    group='control' if not m else ('uniform' if sw>100 else 'localized')+('_moving' if beta else '_static')
                    yield 4,tau*m/160,14,chi,phase,0.,group,beta,sw,m
    for beta in [.64,-.64]:yield 4,tau*14/160,14,1,0,0.,'blank',beta,10.,14
def create(td):
    exe=td+'/spectrum'
    subprocess.run(['c++','-std=c++17','-O3','branch.cpp','-o',exe],check=True)
    proc=subprocess.Popen([exe],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
    print(K,*f,file=proc.stdin,flush=True)
    out=[];refs={};probe=calibrator(td)
    for i,(n,q,ofs,chi,phase,rotation,group,beta,sw,m) in enumerate(schedule_cases()):
        c=setup(n,beta,group=group)
        c.update(index=i,probe=0,sv=0.,bw=ofs,current=1.,sw=sw,m=m,q=q,chi=chi,phase=phase,rotation=rotation)
        c['modes']=[probe.calibrate(c,1),mode(2,n,q)]
        z=c['modes'][1]
        u=realspace(c,z,1.,sw)
        omega=z['omega'];factor=complex(*z['prev'])
        if chi==0:
            phi=phase*pi/4
            g=cmath.exp(1j*(phi+rotation))
            disp=(0 if phase==2 else sqrt(2)*cos(phi))*g
            prev=sqrt(2)*(cmath.exp(-1j*phi)*factor).real*g
        else:
            a=sqrt((1+chi)/2);b=sqrt((1-chi)/2)*[1,1j,-1,-1j][phase]
            disp=(a+b)*cmath.exp(1j*rotation)
            prev=(a*factor+b*factor.conjugate())*cmath.exp(1j*rotation)
        z['prev']=[prev.real,prev.imag]
        c['disp']=[disp.real,disp.imag]
        print(n,2,c['M'],c['W'],c['sx'],c['sw'],q,*z['prev'],*c['disp'],*z['cell'],file=proc.stdin,flush=True)
        norm0,L,E,A,N=map(float,proc.stdout.readline().split())
        h=.2/n
        error=max(abs(norm0/u['norm']-1),abs(L/u['full']-1),abs(A-(disp.conjugate()*prev).imag*u['norm']/h)/u['action'])
        assert error<1e-8,(error,i)
        if group=='rest':refs[n]=E
        amp=.03*sqrt(refs[n]/E) if group!='blank' else 0
        init={k:u[k]*abs(disp)**2 for k in ['norm','blend','full']}
        init.update(energy=E,action=A,negative=N,prev_norm=u['norm']*abs(prev)**2)
        c.update(period=tau/omega,source=amp,initial={k:x*amp**2 for k,x in init.items()},error=error)
        print(i,n,group,q,ofs,chi,phase,c['period'],amp,A/u['action'],error,flush=True)
        assert 2*c['period']<51.2
        out.append(c)
    probe.p.stdin.close();assert probe.p.wait()==0
    proc.stdin.close();assert proc.wait()==0
    return out
if __name__=='__main__':
    with tempfile.TemporaryDirectory() as td:cases=create(td)
    if '--verify' in sys.argv:
        old=json.loads(Path('schedule.json').read_text())
        assert len(old)==len(cases)
        for a,b in zip(cases,old):
            assert all(abs(x-b['initial'][k])<1e-8*max(1,abs(x)) for k,x in a['initial'].items())
            assert abs(a['modes'][0]['q']-b['modes'][0]['q'])<1e-8
            assert abs(a['source']-b['source'])<1e-8 and abs(a['period']-b['period'])<1e-8
    else:Path('schedule.json').write_text(json.dumps(cases,indent=2,allow_nan=False)+'\n')
