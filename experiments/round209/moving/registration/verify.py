from pathlib import Path
import sys,os,gzip,json,tempfile,hashlib
from fractions import Fraction as Q
here=Path(__file__).resolve().parent
root=here.parent/'checks' if len(sys.argv)==1 else Path(sys.argv[1]).resolve()
os.chdir(root)
for line in Path('archive.sha256').read_text().splitlines():
    h,p=line.split()
    assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h
sys.path.insert(0,str(root))
from verify import row_data,estimate,linear,phase,pi,c2,sqrt,floor,bisect_left
def raw_pair(dot,x,h):
    U,D,_=dot
    z=x/h;j=floor(z)
    u=linear(U,z)
    d=linear(D,z)/u
    G={i:(U[i-2]-8*U[i-1]+8*U[i+1]-U[i+2])/(12*h) for i in (j,j+1)}
    g=linear(G,z)/u
    if d.imag>=0 or d.imag*d.imag<=c2*g.imag*g.imag:return None
    return -d.real/d.imag,sqrt(d.imag*d.imag-c2*g.imag*g.imag),u
def library(d,h):
    values=[raw_pair(dot,0.,h)for dot in d]
    assert all(x!=None for x in values)
    F=[0.]
    for x,y in zip(values,values[1:]):
        inc=phase(x[2]/y[2])
        assert 0<inc<pi
        F.append(F[-1]+inc)
    return dict(H=[x[0]for x in values],W=[x[1]for x in values],F=F)
def bracket(pair,ref):
    ht,w,_=pair
    roots=[]
    for i,(a,b)in enumerate(zip(ref['H'],ref['H'][1:])):
        if min(a,b)-1e-13<=ht<=max(a,b)+1e-13:
            if abs(a-b)<1.e-14:return []
            t=(ht-a)/(b-a)
            k=i+t
            if roots and abs(k-roots[-1][1])<1.e-7:continue
            freq=ref['W'][i]*(1-t)+ref['W'][i+1]*t
            p=ref['F'][i]*(1-t)+ref['F'][i+1]*t
            roots.append((abs(freq-w),k,p))
    return sorted(roots)
def diagnose(record,ref,h):
    # record is a sequence of unlabeled apertures. No starting age or speed.
    first=record[0]
    est=estimate('complex',h,*first[:2])
    result=dict(estimate=est)
    def fail(s):
        result.update(error=s)
        return result
    if 'fail'in est:return fail('center')
    x=est['x'];v=est['v']
    pair=raw_pair(first,x,h)
    if not pair:return fail('not timelike')
    candidates=bracket(pair,ref)
    result.update(candidates=candidates,H=pair[0],W=pair[1])
    if not candidates:return fail('missing')
    if len(candidates)>1 and candidates[1][0]-candidates[0][0]<1.e-10:return fail('tie')
    e,k,p=candidates[0]
    result['start']=k*.1
    F=ref['F']
    times=[]
    prev=None
    for i,d in enumerate(record):
        xi=x+v*i*.1
        if abs(xi)>4:return fail('aperture')
        u=linear(d[0],xi/h)
        if i>0:
            inc=phase(prev/u)
            if not (0<inc<pi):return fail('phase')
            p+=inc
        prev=u
        if p<0 or p>F[-1]:return fail('outside')
        j=max(1,bisect_left(F,p))
        times.append(.1*(j-1+(p-F[j-1])/(F[j]-F[j-1])-k))
    if abs(v)<1.e-10:return fail('stationary')
    factor=sqrt(1-v*v/c2)
    err=max(abs(z-i*.1*factor)for i,z in enumerate(times))/(.1*(len(times)-1)*factor)
    delay=[(i*.1-t)/(i*.1*(1-factor))for i,t in enumerate(times)if i]
    good=err<.01 and .95<=delay[-1]<=1.05
    result.update(relative=err,ratio=delay[-1],accepted=sum(.95<=q<=1.05 for q in delay),duration=len(delay),timing=good,H_only=good and len(candidates)==1)
    return result
def runs(ref):
    segments=[];orientation=0
    for i in range(len(ref['H'])-1):
        a,b=map(Q,ref['H'][i:i+2])
        if a==b:return []
        x,y=map(Q,ref['W'][i:i+2])
        s=1 if b>a else -1
        if s!=orientation:
            segments.append([])
            orientation=s
        segments[-1].append((min(a,b),max(a,b),x,y,a,b,i))
    return segments
def cert(segment_list,result):
    if 'start'not in result:return dict(error='no selected root')
    h=Q(result['H']);w=Q(result['W'])
    index=result['candidates'][0][1]
    groups=[i for i,run in enumerate(segment_list)if run[0][-1]<index<run[-1][-1]+1]
    if len(groups)!=1:return dict(error='end or flat')
    group=groups[0]
    run=segment_list[group]
    others=[q for i,row in enumerate(segment_list)if i!=group for q in row]
    eta=Q(1,10**10)
    def f(rec,H):
        l,r,x,y,a,b,_=rec
        return x+(y-x)*(H-a)/(b-a)
    def ok(e):
        if min(q[0]for q in run)>=h-e or max(q[1]for q in run)<=h+e:return False
        chosen=[q for q in run if q[0]<=h+e and q[1]>=h-e]
        challengers=[q for q in others if q[0]<=h+e and q[1]>=h-e]
        for a in chosen:
            for b in challengers:
                lo=max(a[0],b[0],h-e);hi=min(a[1],b[1],h+e)
                if lo>hi:continue
                vals=[]
                for t in (lo,hi):
                    A=f(a,t);B=f(b,t)
                    vals.extend([B-A,A+B-2*(w-e),A+B-2*(w+e)])
                if not (min(vals)>eta or max(vals)<-eta):return False
        return True
    value=next((10.**-k for k in range(2,8)if ok(Q(1,10**k))),None)
    return dict(run=group,total=len(segment_list),at_least=value)
def exercise(ref,record,h):
    z=diagnose(record,ref,h)
    z['certificate']=cert(runs(ref),z)
    return z

if __name__=='__main__':
    out={};refs={}
    cases=json.loads(Path('cases.json').read_text())
    raw=json.loads(gzip.decompress(Path('data.gz').read_bytes()))
    with tempfile.TemporaryDirectory()as tmp:
        os.chdir(tmp)
        for n,c in cases.items():
            free=c['d']==8
            p=n+('.probe'if free else '.txt')
            assert Path(p).name==p
            Path(p).write_text(raw[p])
            d=row_data(c,n,free)
            if not c['velocity']:
                refs[c['d']]=library([d[j]for j in range(270,421)],c['h']);continue
            a=out[n]=[exercise(refs[c['d']],[d[j]for j in range(start,394)],c['h'])for start in (294,304,314)]
            print(n)
            for q in a:
                print(' roots',len(q.get('candidates',[])),'initial age',q.get('start'),'timing',q.get('accepted'),'/',q.get('duration'),'radius',q['certificate'].get('at_least'),q.get('error',''))
        os.chdir(here)
    Path(root.name+'.json').write_text(json.dumps(out,indent=1,allow_nan=False)+'\n')
