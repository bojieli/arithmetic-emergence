from envelope import *
from functools import lru_cache
def designs():
    for n in (1,2,4,8):
        for q in (0.,.55):
            for law in ('blend','full'):
                yield (n,q,law,'primary',.30,.032,160,False)
        for q in (0.,.55):yield(n,q,'blend','free',.30,0.,160,False)
    for law in ('blend','full'):
        yield (4,0.,law,'half_amp',.15,.032,160,False)
        yield (4,0.,law,'half_gamma',.30,.016,160,False)
        for q in (0.,.55):yield (4,q,law,'box',.30,.032,208,False)
    for n in (2,4,8):
        for law in ('blend','full'):
            for q in (0.,.55):yield (n,q,law,'strong',.30,.128,160,False)
            yield (n,.55,law,'pair',.30,.032,160,True)
            yield (n,.55,law,'strong_pair',.30,.128,160,True)
    for q in (0.,.55):
        for law in ('blend','full'):yield (16,q,law,'finer',.30,.032,160,False)
def create(td):
    exe=td+'/solver'
    subprocess.run(['c++','-std=c++17','-O3','branch.cpp','-o',exe],check=True)
    proc=subprocess.Popen([exe],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
    print(K,*f,file=proc.stdin,flush=True)
    @lru_cache(None)
    def spectral(n,span,r,q):
        z=mode(r,n,q)
        print(n,r,5*span*n,5*span*n,5.5,10.,q,*z['prev'],1.,0.,*z['cell'],file=proc.stdin,flush=True)
        values=list(map(float,proc.stdout.readline().split()))
        return values
    out=[]
    for i,(n,q,law,group,amp,strength,span,paired) in enumerate(designs()):
        c=setup(n,0.,group=group,source=amp,probe=amp*.5 if paired else 0.,span=span,offset=9 if paired else 0)
        c.update(index=i,T=50,law=law,coupling=strength,q=q,paired=paired,span=span)
        c['modes']=[mode(1,n,-.35),mode(2,n,q)]
        energies=[];actions=[];errors=[]
        for j,a in enumerate((c['amp'],c['source'])):
            if a==0:
                energies.append(0.);actions.append(0.);continue
            z=c['modes'][j]
            norm,L,E,A,negative=spectral(n,span,j+1,z['q'])
            direct=realspace(c,z,1.,10.)
            errors.extend([abs(norm/direct['norm']-1),abs(L/direct['full']-1),abs(A/direct['action']-1)])
            energies.append(.5*(.2/n)**2*a*a*E)
            actions.append((.2/n)**2*a*a*A)
        c.update(energy=energies,action=actions,spatial_error=max(errors))
        assert max(errors)<1.e-8
        out.append(c)
        print(i,n,group,law,q,energies,actions,max(errors),flush=True)
    proc.stdin.close();assert proc.wait()==0
    return out
if __name__=='__main__':
    with tempfile.TemporaryDirectory() as td:cases=create(td)
    if '--verify' in sys.argv:
        old=json.loads(Path('schedule.json').read_text())
        assert len(old)==len(cases)
        for a,b in zip(cases,old):
            assert all(abs(x-y)<1.e-8 for k in ('energy','action') for x,y in zip(a[k],b[k]))
    else:Path('schedule.json').write_text(json.dumps(cases,indent=2,allow_nan=False)+'\n')
