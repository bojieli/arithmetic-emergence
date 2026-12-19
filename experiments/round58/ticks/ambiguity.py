"""Retrospective check of the unwrapped phase initial condition and blank sign symmetry."""
from run import *
from filtering import filtered
def counts(data,pre):
    known=projections(data,pre,False)['global']
    avg=filtered(known)
    return dict(raw=measure(range(601),known)['pair']['count'],filtered=measure(range(601),avg)['pair']['count'])
out=[]
for axis in range(3):
    path=Path(f'axis{axis}_extended1.txt')
    if not path.exists():continue
    d,p=read(path)
    for k in range(4):
        r=d[k,0];z=d[k,1]
        q=[complex(*v[25:27]) for v in r]
        c=unwrapped(p+q)[len(p):];c0=unwrapped(q)
        turns=round((c[0]-c0[0])/math.tau)
        assert all(abs(phase-base-math.tau*turns)<1e-10 for phase,base in zip(c,c0))
        err=max(abs(v[i]+v[i+4]) for v in z for i in range(25,29))
        assert err<1e-8
        row=dict(axis=axis,case=k,turns=turns,phase_shift=math.remainder(math.tau*alpha*turns,math.tau),
            full=counts(r,p),omit_prefix=counts(r,[]),blank_sign_symmetry_error=err,
            min_carrier=min(map(abs,q)),max_carrier=max(map(abs,q)),
            min_blank=min(abs(complex(*v[25:27])) for v in z),max_blank=max(abs(complex(*v[25:27])) for v in z))
        out.append(row)
        print(axis,k,turns,round(row['phase_shift'],4),row['full'],row['omit_prefix'],err)
Path('ambiguity.json').write_text(json.dumps(out,indent=2)+'\n')
