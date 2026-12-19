from phasecheck import *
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
def scan(label):
    direct=label in ('active','direct')
    groups=([jobs(j)for j in range(4)]if label=='direct' else [small(4)]if label=='active' else [small(d)for d in (2,4,8)]+[jobs(4)])
    data={};refs={}
    for cases in groups:
        for name,c in cases.items():
            if not direct and c['gamma']:continue
            if direct and not Path(name+'.txt').exists():continue
            d=row_data(c,name,not direct);h=c['h']
            if not c['velocity']:
                refs[name]=library([d[j]for j in range(270,421)],h),prepare(c,d)
                continue
            ref,base=refs[f"d{c['d']}L{c['period']}restp0g{round(c['gamma']*1000)}"]
            z=data[name]=[]
            coarse=evaluate(c,d,base).get('blind')
            for start in (294,304,314):
                q=diagnose([d[j] for j in range(start,394)],ref,h)
                if start==294 and coarse and 'start'in q:q['coarse_delta']=q['start']+27-coarse['start']
                z.append(q)
            print(name,[(len(q.get('candidates',[])),round(q.get('start',-1),4),round(q.get('ratio',-1),6),q.get('accepted',q.get('error')))for q in z])
    return data
if __name__=='__main__':
    for k in sys.argv[1:]:
        Path('register'+k+'.json').write_text(json.dumps(scan(k),allow_nan=False,indent=1)+'\n')
