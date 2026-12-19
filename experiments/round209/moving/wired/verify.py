from pathlib import Path
import sys,os,gzip,json,tempfile,hashlib
from fractions import Fraction as Q
here=Path(__file__).resolve().parent
root=here.parent/'checks'
os.chdir(root)
for line in Path('archive.sha256').read_text().splitlines():
    h,p=line.split()
    assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h
sys.path.insert(0,str(root))
from verify import row_data,estimate,linear,phase,pi,c2,sqrt,floor,bisect_left,tau,A,B,r,exp,speed,sin,cos,prepare,adversary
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
def plan(h,late):
    radius=round(3/h)-(0 if late else 6)
    extent=radius+2
    cost=sum(abs(x)+abs(y)+abs(j)for x in range(-2,3)for y in range(-2,3)for j in range(-extent,extent+1))
    hops=extent+4
    first=314 if late else 304
    assert 27.4+hops*h<=first*.1+1.e-12
    return dict(radius=radius,extent=extent,max_hops=hops,sensors=25*(2*extent+1),readings=125*(2*extent+1),
       hops_per_snapshot=cost,snapshots=5+394-first+2,arrival=27.4+hops*h,first=first,lag=.2+hops*h)
def project(x,y,t,residues):
    q=2/5*sum((b-residues[0])*exp(-2j*tau*(z-x*y)/5)for z,b in enumerate(residues))
    return q/(r if t%4 in (1,2)else 1.)
def blank(h,a,alt):
    blank=[]
    for t in range(5):
        row={}
        for j in range(-a['extent'],a['extent']+1):
            z=0j
            for x in range(-2,3):
                for y in range(-2,3):
                    b=(-1)**(x+y+j+t)*(A if t%4 in (0,3)else B) if alt else 0.
                    z+=(1 if y==0 else (sqrt(5)-1)/4)*project(x,y,round((27+.1*t)/h),[b]*5)
            assert z==0j
            row[j]=z
        blank.append(row)
    return pilot(blank,h,a)
def derive(stream,j):
    return {i:(stream[j-2][i]-8*stream[j-1][i]+8*stream[j+1][i]-stream[j+2][i])/1.2 for i in stream[j]}
def pilot(frames,h,cost):
    U=frames[2];D=derive(frames,2);N=cost['radius']
    maximum=max(map(abs,U.values()))
    if maximum==0:return dict(fail='blank')
    G={i:(U[i-2]-8*U[i-1]+8*U[i+1]-U[i+2])/(12*h)for i in range(-N,N+1)}
    F={i:(D[i].conjugate()*g).imag for i,g in G.items()}
    choices=[]
    for i in range(-N,N+1):
        if F[i]==0:z=i;g=G[i]
        elif i==N or F[i]*F[i+1]>=0:continue
        else:
            z=i+F[i]/(F[i]-F[i+1])
            g=G[i]+(G[i+1]-G[i])*(z-i)
        d=linear(D,z);amp=abs(linear(U,z))
        if amp<.1*maximum or abs(d)<1e-14:continue
        v=-c2*(g/d).real
        if abs(v)<.6*speed:choices.append((amp,-abs(z),z*h,v))
    if not choices:return dict(fail='missing pilot center')
    amp,_,x,v=max(choices)
    return dict(x=x,v=v,amp=amp,count=len(choices))
def collect(d,j,route):
    return {i:d[j][0][i]for i in range(-route['extent'],route['extent']+1)}
def stored(d,h,route):
    stream=[collect(d,j,route)for j in range(270,421)]
    return library([(stream[i],derive(stream,i),None)for i in range(2,len(stream)-2)],h)
def decode(first,stream,h,ref,route):
    e=pilot(first,h,route)
    out=dict(pilot=e)
    def fail(s):
        out['error']=s
        return out
    if 'fail'in e:return fail(e['fail'])
    v=e['v']
    if abs(v)<1e-7:return fail('stationary')
    x0=e['x']+v*(route['first']-272)*.1
    pos=[x0+v*.1*j for j in range(len(stream)-2)]
    out.update(x0=x0,end=pos[-1])
    if max(map(abs,pos))>route['radius']*h:return fail('aperture exit')
    if floor(x0/h)+3>route['extent']:return fail('support')
    sample=raw_pair((stream[2],derive(stream,2),None),x0,h)
    if not sample:return fail('initial phase derivative')
    roots=bracket(sample,ref)
    out['roots']=roots
    if not roots or len(roots)>1 and roots[1][0]-roots[0][0]<1e-10:return fail('age ambiguity')
    _,k,p=roots[0];phi=ref['F']
    ages=[]
    for i,x in enumerate(pos):
        u=linear(stream[i+2],x/h)
        if not abs(u):return fail('zero signal')
        if i:
            inc=phase(prev/u)
            if inc<=0 or inc>=pi:return fail('phase')
            p+=inc
        prev=u
        if p<0 or p>phi[-1]:return fail('library range')
        j=max(1,bisect_left(phi,p))
        ages.append(.1*(j-1+(p-phi[j-1])/(phi[j]-phi[j-1])-k))
    f=sqrt(1-v*v/c2)
    ratios=[(i*.1-z)/(i*.1*(1-f))for i,z in enumerate(ages)if i]
    err=max(abs(z-i*.1*f)for i,z in enumerate(ages))/(.1*f*(len(ages)-1))
    out.update(ratio=ratios[-1],relative=err,accepted=sum(.95<=a<=1.05 for a in ratios),duration=len(ratios),
        timing=.95<=ratios[-1]<=1.05 and err<.01,age=k*.1)
    return out
def arrival(d,ref,h,route,rest):
    pilot_data=[collect(d,j,route)for j in range(270,275)]
    series=[collect(d,j,route)for j in range(route['first']-2,394)]
    a=decode(pilot_data,series,h,ref,route)
    if d[294][2]and 'timing'in a:
        z=[]
        for i,t in enumerate(range(route['first'],394)):
            x=a['x0']+a['pilot']['v']*.1*i
            j=(1 if x>=0 else -1)*floor(abs(x)/h+.5)
            z.extend(d[t][2][j]+rest[t][2][0])
        a['floor']=min(z)
        a['joint']=min(z)>.5 and a['timing']
    return a
def check_blanks(h):
    records=[]
    for k in range(2):
        a=plan(h,k)
        t=[blank(h,a,w)for w in (False,True)]
        assert all(q.get('fail')=='blank'for q in t)
        records.append(dict(route=a,blanks=t))
    return records
def closest(x):return (1 if x>=0 else -1)*floor(abs(x)+.5)
def weigh(h,trial,rest,start,x,v,b=0.):
    r=round(4/h)
    positions=[x+v*(j-start)/10+b*sin(pi*(j-start)/(393-start)) for j in range(start,394)]
    values=[];margins=[]
    for t,pos in enumerate(positions,start):
        k=closest(pos/h)
        assert abs(k)<=r
        z=trial[t]
        samples=(*z[k],*rest[t][0])
        low=min(samples);values.append(samples)
        edge=min(r+1-abs(k),min([abs(i-k)for i,row in z.items()if min(row)<=.5],default=2*r+1))
        margins.append(edge if min(rest[t][0])>.5 else 0)
    counts=[sum(min(q)>.5 for q in values)]
    floors=list(map(min,zip(*values)))
    return dict(worst=floors,minimum=min(floors),admitted=counts[0],n=len(values),first_failing_steps=min(margins),
        sampled_radius=(min(margins)-1)*h if min(margins)else None)
def metrics(h,trial,rest,registration,causal,fit):
    out=dict(origin=weigh(h,trial,rest,294,0.,0.))
    for j,q in enumerate(registration):
        e=q['estimate']
        if 'fail'in e or 'error'in q:continue
        out['line'+str(j)]=weigh(h,trial,rest,294+j*10,e['x'],e['v'])
        if j==0 and fit.get('modified'):
            b=fit['bend']*(1 if e['v']>=0 else -1)
            out['bend']=weigh(h,trial,rest,294,e['x'],e['v'],b)
    for j,q in enumerate(causal):
        if 'error'in q:continue
        out['wire'+str(j)]=weigh(h,trial,rest,304+j*10,q['x0'],q['pilot']['v'])
        if 'floor'in q:assert abs(q['floor']-out['wire'+str(j)]['minimum'])<1.e-10
    return out
def load_tables(c,n,free):
    if free:
        p=Path(n+'.axial')
        if not p.exists():return None
        rows=[json.loads(q)for q in p.read_text().splitlines()]
        if len(rows)<100:return None
        assert [q['j']for q in rows]==list(range(294,394))
        return ({q['j']:{i-160:w for i,w in enumerate(q['sums'])} for q in rows},
            dict(denom=max(q['denom']for q in rows),diff=max(q['diff']for q in rows)))
    d=row_data(c,n,False)
    return {t:q[2]for t,q in d.items()},{}
def synthetic():
    residuals=[]
    for t in range(4):
        for x in range(-2,3):
            for y in range(-2,3):
                u=complex(.4,-.3)*exp(.234j*(t-x+2*y))
                g=r if t in (1,2)else 1.
                field=[(-1)**(x+y+t)*B+g*(u*exp(2j*tau*(z-x*y)/5)).real for z in range(5)]
                residuals.append(abs(project(x,y,t,field)-u))
    assert max(residuals)<1e-12
    return max(residuals)
if __name__=='__main__':
    for line in (here/'archive.sha256').read_text().splitlines():
        h,p=line.split()
        assert hashlib.sha256((here/p).read_bytes()).hexdigest()==h
    config=json.loads(Path('cases.json').read_text())
    raw=json.loads(gzip.decompress(Path('data.gz').read_bytes()))
    raw.update(json.loads(gzip.decompress((here/'axial.gz').read_bytes())))
    check={};records={};out=dict(positive=synthetic(),widths=check,records=records)
    with tempfile.TemporaryDirectory()as tmp:
        os.chdir(tmp)
        for p,text in raw.items():
            assert Path(p).name==p
            Path(p).write_text(text)
        for n,c in config.items():
            free=c['d']==8
            d=row_data(c,n,free)
            h=c['h']
            if h not in check:check[h]=check_blanks(h)
            trial,test=load_tables(c,n,free)
            if not c['velocity']:
                ref=[stored(d,h,a['route'])for a in check[h]]
                library0=library([d[i]for i in range(270,421)],h)
                rest=d;rt=trial
            wires=[arrival(d,v,h,k['route'],rest)for k,v in zip(check[h],ref)]
            a=records[n]=dict(wires=wires,check=test)
            if not c['velocity']:
                assert all(q.get('error')=='stationary' for q in wires)
                continue
            regs=[exercise(library0,[d[j]for j in range(start,394)],h)for start in (294,304,314)]
            a['ages']=regs
            a['paths']=metrics(h,trial,rt,regs,wires,adversary(c,d,prepare(c,rest),rest))
            for i,q in enumerate(wires):
                z=a['paths'].get('wire'+str(i),{})
                print(n,i,q.get('ratio'),q.get('accepted',q.get('error')),'/',q.get('duration'),'floor',z.get('minimum'),'radius',z.get('sampled_radius'))
        os.chdir(here)
    Path('results.json').write_text(json.dumps(out,indent=1,allow_nan=False)+'\n')
