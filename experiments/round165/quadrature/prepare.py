from envelope import *
def schedule_cases():
    for n in (4,2,8):
        for q in (0.,.47,.71):
            for offset in ([0,14] if n==4 else [0]):
                for chi in [1,-1,0]:
                    for phase in ([0] if chi else [0,1,2,3]):
                        group='rest' if q==0 and chi==1 and not offset else 'fine' if n==8 else 'coarse' if n==2 else 'sign' if chi else 'balanced'
                        yield n,q,offset,chi,phase,0.,group
                if offset:
                    for chi in (.6,-.4):yield n,q,offset,chi,1,0.,'biased'
        if n==4:
            for chi,phase in [(1,0),(0,1),(0,2)]:yield n,.47,14,chi,phase,.83,'rotation'
            yield n,.47,14,1,0,0.,'blank'
def create(td):
    exe=td+'/spectrum'
    subprocess.run(['c++','-std=c++17','-O3','branch.cpp','-o',exe],check=True)
    proc=subprocess.Popen([exe],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
    print(K,*f,file=proc.stdin,flush=True)
    out=[];refs={}
    for i,(n,q,ofs,chi,phase,rotation,group) in enumerate(schedule_cases()):
        c=setup(n,0,group=group)
        c.update(index=i,probe=0,sv=0.,bw=ofs,current=1.,sw=10.,q=q,chi=chi,phase=phase,rotation=rotation)
        c['modes']=[mode(1,n,0.),mode(2,n,q)]
        z=c['modes'][1]
        u=realspace(c,z,1.,10.)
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
    proc.stdin.close();assert proc.wait()==0
    return out
if __name__=='__main__':
    with tempfile.TemporaryDirectory() as td:cases=create(td)
    if '--verify' in sys.argv:
        old=json.loads(Path('schedule.json').read_text())
        assert len(old)==len(cases)
        for a,b in zip(cases,old):
            assert all(abs(x-b['initial'][k])<1e-8*max(1,abs(x)) for k,x in a['initial'].items())
            assert abs(a['source']-b['source'])<1e-8 and abs(a['period']-b['period'])<1e-8
    else:Path('schedule.json').write_text(json.dumps(cases,indent=2,allow_nan=False)+'\n')
