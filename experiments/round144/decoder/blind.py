from score import *
# Equal known magnitude, shape, finite time grid and common transverse gains.
def make(n):
    empty=data[0][1][n][11:]
    u=minus(data[1][1][n][11:],empty)
    y=[minus(h[n][11:],empty)for _,h in data[2:7]]
    for i in range(-1,5):
        x=[u[(a-5*i)%25] for a in range(25)] if i>=0 else [0]*25
        for j in range(-1,5):
            b=y[j] if j>=0 else [0]*25
            yield [k+l+m for k,l,m in zip(empty,x,b)],n,i,j
bank=[v for n in range(160) for v in make(n)]
def match(sample):
    v=sample[11:]
    best,nextbest=(math.inf,)*4,(math.inf,)*4
    for t,n,a,b in bank:
        d=0
        for p,q in zip(t,v):
            d+=(p-q)**2
            if d>nextbest[0]:break
        trial=(d,n,a,b)
        if trial<best:best,nextbest=trial,best
        elif trial<nextbest:nextbest=trial
    d,n,a,b=best
    return dict(frame=n,a=a,b=b,product=a*b%5 if min(a,b)>=0 else 5,gap=(math.sqrt(nextbest[0])-math.sqrt(d))/norm(v))
unknown=[]; conventional=[]
for job,r in data:
    tag,a,b,p,m,z=job
    if tag=='unknown':
        tests=[match(r[n]) for n in frames]
        unknown.append(dict(job=job,samples=tests))
    if tag=='conventional':
        blank=data[0][1]
        idx=[min(range(160),key=lambda n:norm(minus(blank[n][11:],w[11:])))for w in r]
        labels=[decode(w,round(w[1]-blank[n][1]))for w,n in zip(r,idx)]
        conventional.append(dict(job=job,timesCorrect=sum(i==j for i,j in enumerate(idx)),first=first(labels)))
print('standard',conventional)
for i,f in enumerate(frames):
    rows=[(q['job'],q['samples'][i])for q in unknown]
    print(f,len(rows),sum(j[1:3]==[x['a'],x['b']]for j,x in rows),sum(x['frame']==f for j,x in rows),
          sum(x['product']==j[1]*j[2]%5 for j,x in rows),min((x['gap']for j,x in rows),default=None))
json.dump(dict(conventional=conventional,unknown=unknown),open('blind.json','w'),indent=1)
