from cmath import phase
from inspect_local import *
from run import line
from refine import small
from math import remainder
from statistics import fmean
from bisect import bisect_left
def gain(d,k):
    return tuple({i:k*q for i,q in z.items()}for z in d[:2])+d[2:]
def H(x,d,h):
    U,D,_=d
    y=linear(D,x/h)/linear(U,x/h)
    return y.real/(-y.imag)
def cross(target,values):
    roots=[]
    for j,(a,b)in enumerate(zip(values,values[1:])):
        if min(a,b)-1e-13<=target<=max(a,b)+1e-13:
            if abs(a-b)<1e-14:return []
            t=28.4+(j+(target-a)/(b-a))*.1
            if not roots or abs(t-roots[-1][0])>1.e-8:roots.append((t,.1/(b-a)))
    return roots
def prepare(c,d):
    p,tr=extract(c,d,'complex',linear,True)
    assert tr
    ref=line(tr[270:421],'local')
    assert ref[2]['lo']>0
    h=[H(tr[i]['paths']['local']['x'],d[i],c['h'])for i in range(284,305)]
    return dict(phase=ref[1],H=h,est=p)
def evaluate(c,d,ref,scale=1.):
    k=c['h'];s=estimate('complex',k,*gain(d[294],scale)[:2])
    if 'fail'in s:return dict(error='local estimator')
    z=s['x'];v=s['v'];h=H(z,gain(d[294],scale),k)
    x=[z+v*i*.1 for i in range(100)]
    if max(map(abs,x))>4:return dict(error='aperture')
    signals=[scale*linear(d[294+i][0],point/k)for i,point in enumerate(x)]
    phi=[0.]
    for a,b in zip(signals,signals[1:]):phi.append(phi[-1]+remainder(phase(a)-phase(b),tau))
    step=[b-a for a,b in zip(phi,phi[1:])]
    cal=ref['phase']
    def infer(level):
        if level<cal[0]or level+phi[-1]>cal[-1]or min(step)<=0 or max(step)>=pi:return None
        age=[]
        for q in phi:
            t=level+q
            if t<cal[0]or t>cal[-1]:return None
            j=max(1,bisect_left(cal,t));age.append((j-1+(t-cal[j-1])/(cal[j]-cal[j-1]))*.1)
        f=sqrt(1-v*v/c2)
        err=[age[j]-age[0]-j*.1*f for j in range(100)]
        ratios=[(j*.1-age[j]+age[0])/(j*.1*(1-f))for j in range(1,100)]
        return dict(start=age[0]+27.,ratio=ratios[-1],accepted=sum(.95<=q<=1.05 for q in ratios),
           min=min(ratios),max=max(ratios),rms=sqrt(fmean(a*a for a in err)),relative=max(map(abs,err))/(9.9*f),
           pass_time=.95<=ratios[-1]<=1.05 and max(map(abs,err))<.099*f)
    guesses=cross(h,ref['H'])
    blind=infer(linear(dict(enumerate(cal)),10*(guesses[0][0]-27.)))if len(guesses)==1 else None
    if scale!=1.:return dict(blind=blind,speed=v,position=z,fixed=infer(cal[24]),h=h)
    offsets=[infer(cal[24]+remainder(-phase(signals[0])-tau*j/16-cal[24],tau))for j in range(16)]
    return dict(blind=blind,speed=v,position=z,h=h,guesses=guesses,fixed=infer(cal[24]),offsets=offsets,original_success=sum(y!=None and y['pass_time']for y in offsets),original_missing=offsets.count(None))
def score(which):
    spectral=which in ('free','fine')
    groups=(jobs(j)for j in range(5 if spectral else 4)) if which in ('free','direct')else (small(d)for d in ((2,4,8)if spectral else(4,)))
    rests={};results={}
    for cases in groups:
        for name,c in cases.items():
            if c['gamma']and spectral:continue
            if not Path(name+('.probe'if spectral else '.txt')).exists():continue
            d=row_data(c,name,spectral)
            if not c['velocity']:
                rests[name]=prepare(c,d);continue
            ref=rests[f"d{c['d']}L{c['period']}restp0g{round(c['gamma']*1000)}"]
            y=evaluate(c,d,ref)
            if not 'error'in y:
                errors=[]
                for scale in (2j,-.4,exp(1.87j)*3.1):
                    a=evaluate(c,d,ref,scale)
                    errors.extend(abs(a[b]-y[b])for b in ('speed','position','h'))
                    for rule in ('blind','fixed'):
                        assert (a[rule]==None)==(y[rule]==None)
                        if a[rule]:errors.extend(abs(a[rule][q]-y[rule][q])for q in ('ratio','relative','start'))
                y['maximum_difference']=max(errors)
            results[name]=y
            print(name,[(round(z['ratio'],6),z['accepted'])if z else None for z in (y.get('blind'),y.get('fixed'))],y.get('guesses'),y.get('original_success'))
    return dict(trajectories=results,references=rests)
if __name__=='__main__':
    for k in sys.argv[1:]:
        d=score(k)
        Path('phase'+k+'.json').write_text(json.dumps(d,indent=1,allow_nan=False)+'\n')
