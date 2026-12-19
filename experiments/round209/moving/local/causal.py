from register import *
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
def batch(label):
    direct=label in ('active','direct')
    groups=([jobs(j)for j in range(4)]if label=='direct' else [small(4)]if label=='active' else [small(d)for d in (2,4,8)]+[jobs(4)])
    refs={};out={};base={}
    for cases in groups:
        for n,c in cases.items():
            if not direct and c['gamma']:continue
            if direct and not Path(n+'.txt').exists():continue
            h=c['h'];d=row_data(c,n,not direct)
            if h not in base:base[h]=check_blanks(h)
            if not c['velocity']:
                refs[n]=([stored(d,h,k['route'])for k in base[h]],d)
            ref,rest=refs[f"d{c['d']}L{c['period']}restp0g{round(c['gamma']*1000)}"]
            a=out[n]=[arrival(d,v,h,k['route'],rest)for k,v in zip(base[h],ref)]
            print(n,[(round(q['pilot'].get('v',-1),5),round(q.get('ratio',-1),5),q.get('accepted',q.get('error')))for q in a])
    return dict(controls=base,cases=out)
if __name__=='__main__':
    for k in sys.argv[1:]:
        Path('causal'+k+'.json').write_text(json.dumps(batch(k),allow_nan=False,indent=1)+'\n')
