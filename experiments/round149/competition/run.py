from pathlib import Path
import math as m, json,sys,subprocess as sp,tempfile,bisect
from concurrent.futures import ThreadPoolExecutor
def stats(r,ref):
    def phase(z):
        h=[0.]
        for x,y in zip(z,z[1:]):h.append(h[-1]+m.remainder(x[3]-y[3],m.tau))
        return h
    p,q=phase(r),phase(ref)
    x=[u[0]for u in r]
    v=[10*(b-a)/r[0][-1] for a,b in zip(x,x[1:])]
    t=[0.]
    for b in v[:300]:t.append(t[-1]+.1*m.sqrt(1-b*b))
    good=min(min(b-a for a,b in zip(h,h[1:]))for h in (p[:301],q))
    if good<=0 or p[300]>q[-1]:return dict(minStep=good)
    def age(u):
        j=max(1,bisect.bisect_left(q,u))
        return .1*(j-1+(u-q[j-1])/(q[j]-q[j-1]))
    delay=30-t[-1]
    i=min(299,int(10*t[-1]))
    lag=q[300]-p[300];expect=q[300]-q[i]-(q[i+1]-q[i])*(10*t[-1]-i)
    return dict(minStep=good,tau=t[-1],delay=delay,observed=30-age(p[300]),
      ratio=(30-age(p[300]))/delay if delay>1e-9 else None,angle=lag,predictedAngle=expect,
      ageError=max(abs(age(a)-b)for a,b in zip(p,t))/t[-1],start=x[0],end=x[300],
      speed=max(map(abs,v[:300])),moment=min(u[2]for u in r[:301]))
def trial(args):
    s,mu,M,L,count=args[:5]
    sx,mx=args[5:] if len(args)>5 else (s,mu)
    basis=bases[M,L]
    raw=sp.check_output([exe,*map(str,[M,L,s,mu,count,sx,mx])],input=basis,text=True)
    r=[[[]for _ in range(count)]for __ in range(2)]
    for line in raw.splitlines():
        mode,a,n,*values=map(float,line.split());r[int(mode)][int(a)].append(values)
    results=dict(s=s,mu=mu,M=M,L=L,sx=sx,mx=mx)
    for mode,key in enumerate(('center','predicted')):
        query=''.join(f'{(a+1)*.05 if a else 0} {s} {mu} .9 {sx} {mx}\n'for a in range(count))
        flags=['1']*(mode+1)
        rows=sp.check_output([ball,str(L),str(M),*flags],input=basis+query,text=True).splitlines()
        scores=[]
        for i,row in enumerate(rows):
            z=list(map(float,row.split()))
            t=stats(r[mode][i],r[mode][0])
            t.update(k=z[2],intensity=z[6:8],charge=z[8:10],ballCenter=z[-1])
            if 'end' in t:assert abs(t['end']-t['ballCenter'])<=.012500001
            scores.append(t)
        results[key]=scores
    print(args,*[(round(min(u['intensity'][0],u['charge'][0]),4),round(u.get('ratio',99),4))for k in ('center','predicted')for u in results[k][1:]],flush=True)
    return results
if __name__=='__main__':
    tag=sys.argv[1]if len(sys.argv)>1 else 'screen'
    if tag=='screen': jobs=[(s,mu,24,120,2)for s in [.18,.20,.22,.24,.26,.28,.30,.35,.40] for mu in [.55,.65,.75,.85,.95]]
    else:jobs=json.load(open(tag+'jobs.json'))
    with tempfile.TemporaryDirectory()as tmp:
        exe=Path(tmp)/'trace';ball=Path(tmp)/'ball'
        for name,path in [('trace.cpp',exe),('ball.cpp',ball)]:
            sp.run(['c++','-std=c++17','-O3',name,'-o',path],check=True)
        bases={(M,L):sp.check_output([sys.executable,'basis.py',str(L),str(M),'--strict'],text=True)for M,L in sorted(set((j[2],j[3])for j in jobs))}
        with ThreadPoolExecutor(4)as pool:
            a=[]
            for z in pool.map(trial,jobs):
                a.append(z);Path(tag+'.json').write_text(json.dumps(a,indent=1))
