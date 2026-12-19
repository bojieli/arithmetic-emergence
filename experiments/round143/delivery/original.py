from pathlib import Path
exec(Path('helpers.txt').read_text().split('data=json')[0])
eta=1+.04*(.2*math.log(84.79318771573914)-.8)
c=(1+1/eta)/2*math.sqrt((1+eta**2)/2*(1+.20890894205034952))
def unanimous(z):return int(z[0]) if len(set(z))==1 else 5
def aperture(w,k):
    ex=len(w)==31
    a=10 if ex else 11+16*k
    loc=round(w[4]/.025)*.025 if ex else w[a-1]
    v=w[a:a+15]
    ilabel=unanimous([(round(5*p/math.tau)*3)%5 if t>=1e-6 and h>1e-6 and z>1e-12 else 5 for z,p,t,h,b in (v[q:q+5] for q in (0,5,10))])
    return loc,ilabel,unanimous(v[4::5])
def summarize(j,r,ref):
    v,tau,t=clock(r,ref)
    want=j[2]*j[3]%5 if min(j[2:4])>=0 and j[6] else 5
    def event(n):
        w=r[n]
        return dict(time=w[0],x=w[4],charge=w[6],intensity=w[7],peak=w[-5]if len(w)==31 else w[59],
            tau=tau[n],age=t[n],ageError=max(abs(x-y)for x,y in zip(t[:n+1],tau[:n+1]))/tau[n] if n else 0)
    def channel(k,ch):
        radius=.6 if k==2 else 4.
        arr=[aperture(w,k)for w in r]
        labels=[a[ch]for a in arr]
        i,label=first(labels,3)
        z=dict(label=label,wrong=sum(b not in (5,want)for b in labels),active=sum(b!=5 for b in labels))
        if i<0:return z
        z['source']=event(i)
        def feasible(n):
            return all(c*(r[n][0]-r[q][0])>=radius+.1+abs(r[n][4]-arr[q][0]) for q in range(i-2,i+1))
        end=next((n for n in range(i,len(r)) if feasible(n)),None)
        if end is not None:
            z['report']=event(end)
            last=max(q for q in range(end+1)if c*(r[end][0]-r[q][0])>=.125+abs(r[end][4]-r[q][4]))
            z['available']=event(last)
            z['retained']=min(r[end][6:8])>=.5
        return z
    z=dict(job=j,want=want,speed=[min(v),max(v)],minAngle=min(y-x for x,y in zip(angle(r),angle(r)[1:])),
           lastEnclosed=max((w[0] for w in r if min(w[6:8])>=.5),default=None))
    if len(r[0])==66:z.update(minSlack=r[-1][65],flowLimits=r[-1][61:63],err=r[-1][60],qmin=r[-1][63])
    for k,key in enumerate(['primary','forward','compact']):
        z[key]=[channel(k,h)for h in (1,2)]
        if len(r[0])==31:break
    return z
out={}
for file in ('old','results'):
    rows=json.load(open(file+'.json'))
    if file=='results' and Path('more.json').exists():rows+=json.load(open('more.json'))
    ref=angle(rows[0][1])
    assert all(x<y for x,y in zip(ref,ref[1:]))
    out[file]=[]
    for j,r in rows:
        z=summarize(j,r,ref)
        out[file].append(z)
        def brief(u):
            return (u['label'],u['wrong'],u.get('source',{}).get('time'),u.get('report',{}).get('time'),round(u.get('report',{}).get('intensity',0),4))
        print(file,j[2:5],j[6],z['want'],z['lastEnclosed'],*[brief(z[key][0]) for key in ['primary','forward','compact'] if key in z])
json.dump(out,open('summary.json','w'),indent=1)
