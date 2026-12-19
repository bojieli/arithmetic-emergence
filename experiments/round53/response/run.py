"""Energy, signed waveform and outward lattice flux analysis."""
import json,math,cmath
from pathlib import Path
here=Path(__file__).resolve().parent
def read(name):
    records=[]
    with open(here/name) as stream:
        for line in stream:
            tag,L,n,p,A,bg,sigma,target,*E=map(float,line.split()[1:])
            hist=[list(map(float,next(stream).split())) for _ in range(701)]
            assert all(h[0]==i and len(h)==18 and all(map(math.isfinite,h)) for i,h in enumerate(hist))
            records.append(dict(tag=int(tag),L=int(L),cycles=int(n),phase=int(p),A=A,background=bg,width=sigma,target=target,energy=E,hist=hist))
    return records
def uniform(B):
    v=u=B;out=[]
    for t in range(701):
        out.append(u)
        v,u=u,2*u-v+.04*(-u+(.2*u*math.log(abs(u)) if u else 0))
    return out
def analyze(r):
    h=r['hist']
    bg=uniform(r['background'])
    n=r['cycles'];den=r['target']
    def stats(i,a,b):
        vals=[h[t][2+2*i]-bg[t] for t in range(a,b)]
        av=sum(vals)/(b-a);rms=math.sqrt(sum(x*x for x in vals)/(b-a))
        amp=2*sum(z*cmath.exp(-2j*math.pi*n*t/400) for z,t in zip(vals,range(a,b)))/(b-a)
        transfer=sum(h[t][3+2*i] for t in range(a,b))
        return dict(mean=av,rms=rms,cos=amp.real,sin=-amp.imag,harmonic=abs(amp),flux=transfer,flux_normalized=transfer/den)
    detectors=[]
    for i in range(8):
        R=4*i+4
        detectors.append(dict(R=R,late=stats(i,200,400),tail=stats(i,500,700),retarded=stats(i,200+5*R,400+5*R),
                         total_flux=sum(t[3+2*i] for t in h[:700])))
    work=sum(x[1] for x in h)
    return dict(**{k:v for k,v in r.items() if k!='hist'},work=work,defect80=r['energy'][2]-r['energy'][0]-work,detectors=detectors)
def checks(rows):
    def curve(tag,n):
        return next(q for q in rows if q['tag']==tag and q['cycles']==n)['hist']
    tests=[]
    for n in range(10,41,6):
        l=curve(0,n);r=curve(4,n)
        even=max(abs(u[i]+v[i]) for u,v in zip(l,r) for i in range(2,18,2))
        flux=max(abs(u[i]-v[i]) for u,v in zip(l,r) for i in range(3,18,2))
        row=dict(cycles=n,peak_even_field=even/2,peak_flux_difference=flux)
        if n in [10,22,34]:
            high=curve(5,n)
            row['max_larger_box_axial_difference']=max(abs(u[i]-v[i]) for u,v in zip(l,high) for i in range(2,18,2))
            row['max_larger_box_flux_difference']=max(abs(u[i]-v[i]) for u,v in zip(l,high) for i in range(3,18,2))
            bg=uniform(.001)
            pos=curve(6,n);neg=curve(7,n)
            row['background_even_means']=[sum(.5*(pos[t][i]+neg[t][i])-bg[t] for t in range(200,400))/200 for i in range(2,18,2)]
        tests.append(row)
    return tests
def ongoing():
    out=[]
    with open(here/'continuous.txt') as f:
        for first in f:
            lines=[first]+[next(f) for i in range(6)]
            E,peak=zip(*[list(map(float,line.split()[-2:])) for line in lines])
            head=next(f).split();L,n=map(int,head[2:4])
            vals=[list(map(float,next(f).split())) for i in range(1201)]
            slices=[]
            for start in range(0,1200,200):
                terms=[]
                for j in range(8):
                    v=[row[2+2*j] for row in vals[start:start+200]]
                    square=sum(x*x for x in v)/len(v)
                    amp=2*sum(x*cmath.exp(-2j*math.pi*n*t/400) for t,x in enumerate(v))/len(v)
                    terms.append(dict(R=4*(j+1),mean=sum(v)/len(v),rms=math.sqrt(square),power=square,amp=abs(amp),
                                      flux=sum(row[3+2*j] for row in vals[start:start+200])))
                slices.append(dict(start=start*.2,work=sum(row[1] for row in vals[start:start+200]),terms=terms))
            out.append(dict(L=L,cycles=n,energies=E,peak_bounds=peak,windows=slices))
            print(L,n,E[-1],max(peak),*(('%.3g %.3g %.3g'%(q['mean'],q['rms'],q['flux'])) for q in terms[3::2]))
    return out

def validation(rows):
    ref=next(q['hist'] for q in rows if q['tag']==0 and q['cycles']==28)
    errors=[]
    for line in open(here/'balance.txt'):
        t,x,work,transfer,_,_,err=map(float,line.split())
        u=ref[int(t)]
        errors.append([abs(x-u[2]),abs(work-u[1]),abs(transfer-u[3]),abs(err)])
    return dict(zip(('amplitude','work','flux','defect_identity'),map(max,zip(*errors))))
if __name__=='__main__':
    rows=read('base.txt')+read('controls.txt')
    tests=checks(rows)
    data=list(map(analyze,rows))
    for v in data:
        if v['tag']<=3:
            print(v['tag'],v['cycles'],'E/work','%.4f'%(v['work']/v['target']),*(('%.3g %.3g %.3g %.3g'%(t['late']['mean'],t['late']['rms'],t['late']['flux_normalized'],t['total_flux']/v['target'])) for t in v['detectors'][3::4]))
    print(tests)
    check=validation(rows);more=ongoing()
    assert len(rows)==36 and len(more)==8
    assert max(check.values())<1e-16
    assert all(v['peak_even_field']==v['peak_flux_difference']==0 for v in tests)
    assert max(abs(row['energy'][2]/row['target']-1) for row in data if not row['background'])<3e-5
    (here/'results.json').write_text(json.dumps(dict(records=data,checks=tests,continuous=more,control=check),indent=2)+'\n')
