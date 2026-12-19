from pathlib import Path
exec(Path('helpers.txt').read_text().split('data=json')[0])
import itertools
import sys
tag=sys.argv[1] if len(sys.argv)>1 else ''
data=json.load(open(tag+'results.json'))
if tag and Path('holdoutresults.json').exists():data+=json.load(open('holdoutresults.json'))
ref=angle(data[0][1])
assert all(a<b for a,b in zip(ref,ref[1:]))
def windows(row,thr):
    return [(round(5*p/math.tau)*3)%5 if w>=1e-6 and a>1e-6 and c>thr else 5 for c,p,w,a,ans in (row[k:k+5]for k in [10,15,20])]
def unanimous(v):return int(v[0])if len(set(v))==1 else 5
def summary(j,r):
    target=j[2]*j[3]%5 if min(j[2:4])>=0 and j[6] else 5
    v,q,t=clock(r,ref)
    def measure(i):
        w=r[i]
        return dict(time=w[0],x=w[4],peakDistance=abs(w[4]-w[5]),enclosed=w[6],intensity=w[7],relativePeak=w[26],
            timeExpected=q[i],age=t[i],ageError=max(abs(x-y)for x,y in zip(q[:i+1],t[:i+1]))/q[i],
            contrast=min(w[10:25:5]))
    def decode(z):
        i,b=first(z,3)
        active=[(k,len(list(v)))for k,v in itertools.groupby(z)if k!=5]
        y=dict(label=b,first=first(z,1),runs=active,longest=max((n for k,n in active),default=0),
            wrong=sum(k not in (5,target)for k in z),event=measure(i) if i>0 else None)
        if i>0 and target!=5:
            y['minMargin']=min(math.pi/5-abs(math.remainder(p-2*target*math.tau/5,math.tau)) for w in r[i-2:i+1] for p in w[11:25:5])
            y['tripleFloor']=min(c for w in r[i-2:i+1] for c in w[10:25:5])
        return y
    def intensity(thr):return decode([unanimous(windows(w,thr))for w in r])
    return dict(job=j,target=target,clock=intensity(1e-12),strict=intensity(1e-10),neutral=decode([unanimous(w[14:25:5])for w in r]),
      peakContrast=max(min(w[10:25:5])for w in r if 26<=w[0]<=30),peakDeviation=max(w[1]for w in r),
      speed=[min(v),max(v)],microSpeed=r[-1][28:30],minQ=r[-1][30],balance=r[-1][27],
      drift=max(abs(w[2]/r[0][2]-1)for w in r),negative=max(w[3]for w in r),minPeak=min(w[26]for w in r),
      minRotation=min(y-x for x,y in zip(angle(r),angle(r)[1:])),end=measure(340))
a=[summary(j,r)for j,r in data]
for z in a:
    print(z['job'][2:7],z['target'],*(z[k]['label']for k in ['neutral','clock','strict']),z['clock']['wrong'],z['clock']['runs'],z['peakContrast'],z['clock']['event'])
Path(tag+'summary.json').write_text(json.dumps(a,indent=1))
