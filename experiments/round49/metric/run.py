"""Analyze stored GPU moments of angular sectors."""
import math, cmath,json,gzip
from pathlib import Path
from collections import defaultdict
here=Path(__file__).resolve().parent
def load(files):
    groups=defaultdict(lambda:defaultdict(list))
    for name in files:
        with (gzip.open if name.endswith('.gz') else open)(here/name,'rt') as f:
            for line in f:
                L,W,dt,h,b,p,j,n,amp,E,re,im,s,x=map(float,line.split())
                key=(int(L),int(W),dt,h,int(b),int(p),amp,E)
                samples=groups[key][int(j)]
                assert len(samples)+1==n
                samples.append((complex(re,im),s,x))
    return groups
def measure(row,dt,tend):
    T=round(tend/dt)
    def moments(name):
        a,b,c=zip(*row[name][:T])
        assert len(a)==T
        return a,sum(b),dt*sum((i+1)*v for i,v in enumerate(b))/sum(b),sum(c)/sum(b)
    a0,b0,t0,x0=moments(-1)
    ax=moments(0)[0]
    norm=lambda x:math.sqrt(sum(abs(u)**2 for u in x))
    err=lambda a,b:norm([x-y for x,y in zip(a,b)])/norm(b)
    out={}
    for j,name in [(-1,'reference'),(0,'actual'),(1,'lapse'),(2,'fixed'),(3,'action_lapse'),(4,'action_conformal')]:
        if j>=3 and j not in row:continue
        i=0 if j==2 and j not in row else j
        a,b,t,x=moments(i)
        out[name]=dict(rel_error=err(a,ax),phase=cmath.phase(sum(z.conjugate()*u for z,u in zip(a0,a))),delay=t-t0,lateral=x-x0,power=b/b0)
    return out
def analyze(groups):
    results=[]
    for (L,W,dt,h,b,p,amp,E),row in groups.items():
        for t in [12,16,20]:
            obs=measure(row,dt,t)
            results.append(dict(L=L,W=W,dt=dt,h=h,b=b,p=p,k=[.6,1,1.4,.9,1.3][p],amplitude=amp,E=E,t=t,obs=obs))
            if t==20 and (p in (1,3) or L==240):
                print(L,dt,h,b,p,*[' '.join('%.6g'%v for v in obs[key].values()) for key in ('actual','lapse','fixed')])
    return results
def check():
    g=load(['small.txt'])
    obs={k[5]:[a for a,b,c in row[0]] for k,row in g.items()}
    errors=defaultdict(list)
    for line in (here/'check.txt').read_text().splitlines():
        j,e,t,x,y=map(float,line.split())
        errors[j,e].append(abs(complex(x,y)-obs[j][int(t)])**2)
    return [dict(probe=j,eps=e,error=math.sqrt(sum(x)/sum(abs(a)**2 for a in obs[j]))) for (j,e),x in errors.items()]
def weak():
    groups=defaultdict(lambda:defaultdict(list));ext=defaultdict(list)
    for line in gzip.open(here/'weak.txt.gz','rt'):
        L,W,dt,h,b,p,j,n,amp,E,re,im,s,x,mn,mx=map(float,line.split())
        key=amp,p,E
        groups[key][int(j)].append((complex(re,im),s,x))
        if j==0:ext[key].append((mn,mx))
    rows=[]
    for key,row in groups.items():
        amp,p,E=key
        for t in [12,16,20]:
            obs=measure(row,.2,t)
            rows.append(dict(amp=amp,p=p,E=E,t=t,Nmin=min(z[0] for z in ext[key][:5*t]),Nmax=max(z[1] for z in ext[key][:5*t]),obs=obs))
            if p in (1,3) and t==20 and amp>=0:print('weak',amp,p,rows[-1]['Nmin'],rows[-1]['Nmax'],*(round(v['rel_error'],9) for v in obs.values()))
    return rows
def direction():
    grouped=defaultdict(list)
    for line in gzip.open(here/'direction.txt.gz','rt'):
        amp,b,k,t,x,w,f,g=map(float,line.split())
        grouped[amp,b,k].append((x,w,f,g))
    results=[]
    for (amp,b,k),row in grouped.items():
        assert len(row)==101
        err=max(abs(row[i+1][j]-row[i][j]-row[i][j+2]) for i in range(100) for j in (0,1))
        assert err<1e-10
        for t in (60,80,100):
            x,w,_,_=row[t]
            if b==0 or amp==0:assert abs(x)<1e-10
            assert abs(x+grouped[amp,-b,k][t][0])<1e-9
            results.append(dict(amp=amp,b=b,k=k,t=.2*t,Px=x,Pw=w,ratio=x/w,balance_error=err))
    return results
if __name__=='__main__':
    groups=load(['base.txt','fine.txt.gz'])
    data=analyze(groups)
    validation=check()
    print(validation)
    more=weak()
    assert max(x['error'] for x in validation if x['eps']==1e-7)<1e-7
    assert all(abs(row['E']-data[0]['E'])<1e-10 for row in data)
    assert len(data)==225 and len(more)==150
    for row in more:
        if row['amp']==0:assert max(v['rel_error'] for v in row['obs'].values())<1e-10
    (here/'results.json').write_text(json.dumps(dict(core=data,extension=more,validation=validation,direction=direction()),indent=2)+'\n')
