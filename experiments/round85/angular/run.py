from analysis import *
import hashlib
def compare(H,R):
    diagnostic=[]
    for q in (0,1,2):
        x=[];y=[];odd=[];even=[]
        for a,b in product((1,2),repeat=2):
            t=H[q,a,b]
            u=R[q,a,b]
            x.extend(t[61:]);y.extend(u[61:])
            for j in range(1,37):
                k=mirror(-1,1,j)
                odd.extend(.5*(t[j*61+w]-t[k*61+w]) for w in range(61))
                even.extend(.5*(u[j*61+w]-u[k*61+w]) for w in range(61))
        direct=[]
        for (qq,a,b),series in R.items():
            if qq!=q or min(a,b)>0:continue
            base=R[q,abs(a),abs(b)]
            direct.extend(series[61*j+w]-base[61*mirror(a,b,j)+w] for j in range(37) for w in range(61))
        diagnostic.append(dict(q=q,rms_angular=rms(y),relative_angular=absolute(x,y)/rms(y),
                                  rms_odd=rms(even),absolute_odd=absolute(odd,even),
                                  relative_odd=absolute(odd,even)/rms(even) if q else None,
                                  signed_symmetry_max=max(map(abs,direct)),signed_symmetry_rms=rms(direct)))
    return diagnostic
def run():
    for line in Path('protocol.sha256').read_text().splitlines():
        sha,f=line.split();assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==sha
    H,G,sizes=jets();R=finite()
    A=axis_check(H,G,sizes)
    assert A['largest_G']<1e-9
    print(A['largest_G'],A['pooled'])
    O=dict(axial=A,comparison=compare(H,R),predicted=angular(H),observed=angular(R))
    print(O['comparison'])
    for k in ('predicted','observed'):
        print(k)
        for r in O[k]:
            if r['m'] not in (1,'write'):continue
            print(r['ring'],r['q'],r['m'],'%.2g %.2g'%(r['minimum'],r['maximum']),r['detected'],r.get('correct'),r.get('signed_correct'),r.get('fit_bound'))
    return O
if __name__=='__main__':Path('results.json').write_text(json.dumps(run(),indent=1,allow_nan=False)+'\n')
