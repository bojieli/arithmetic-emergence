from pathlib import Path
import math,tempfile,subprocess,json,concurrent.futures
cfg=[(20,v,d,.01,1,1) for d in [5,10] for v in [0,.2,.4]]+[(20,v,5,.01,1,1) for v in [-.4,.5,.6]]
def solve(p):
    return [[float(x) for x in l.split()] for l in subprocess.check_output([exe,*map(str,p)],text=True).splitlines()]
with tempfile.TemporaryDirectory() as d:
    exe=d+'/sim'
    subprocess.run(['c++','-std=c++17','-O3','solver.cpp','-o',exe],check=True)
    with concurrent.futures.ThreadPoolExecutor(3) as pool:data=dict(zip(cfg,pool.map(solve,cfg)))
def zeros(rows,index,stride,interpolate):
    # Real field values derived using amplitude and phase only.
    y=[x[index+1]*math.cos(x[index]) for x in rows[::stride]]
    times=[x[0] for x in rows[::stride]]
    out=[]
    for i in range(1,len(y)-2):
        if y[i]*y[i+1]>0 or y[i]==0:continue
        u=y[i]/(y[i]-y[i+1])
        if interpolate:
            a,b,c,d=y[i-1:i+3]
            def f(x):return -a*x*(x-1)*(x-2)/6+b*(x+1)*(x-1)*(x-2)/2-c*(x+1)*x*(x-2)/2+d*(x+1)*x*(x-1)/6
            lo,hi=0.,1.
            for _ in range(45):
                u=(lo+hi)*.5
                if f(u)*b>0:lo=u
                else:hi=u
        out.append(times[i]+u*(times[i+1]-times[i]))
    return out
def slope(x,y):
    m=sum(x)/len(x)
    return sum((t-m)*v for t,v in zip(x,y))/sum((t-m)**2 for t in x)
def compare(t,r,k,stride,cubic):
    # Characterize moving events directly against the corresponding rest event.
    pairs=[list(zip(zeros(t,j,stride,cubic),zeros(r,j,stride,cubic))) for j in (k,k+2)]
    windows=[]
    for low,high in [(0,118),(10,60),(60,118),(20,110)]:
        rates=[]
        for pair in pairs:
            x,y=zip(*[(x,y) for x,y in pair if low<x<high])
            rates.append(slope(x,y))
        windows.append([low,high,*rates,rates[1]/rates[0]-1])
    # common monotone time map from carrier alone, test held-out tag at interleaving events
    err=[]
    for x,y in pairs[1]:
        for (t0,r0),(t1,r1) in zip(pairs[0],pairs[0][1:]):
            if t0<=x<t1:
                err.append((x,y-(r0+(x-t0)*(r1-r0)/(t1-t0))))
                break
    return dict(windows=windows,maxerr=max(abs(y) for x,y in err),residuals=err,events=pairs)
out=[]
for p,t in data.items():
    if not p[1]:continue
    r=data[20,0,p[2],.01,1,1]
    checks=[compare(t,r,*z) for z in [(6,1,True),(6,1,False),(6,2,True),(10,1,True),(14,1,True)]]
    print(p,round(min(row[5] for row in t),4),[round(1e6*w[-1]) for w in checks[0]['windows']],[round(1e6*x['windows'][0][-1]) for x in checks],checks[0]['maxerr'],flush=True)
    out.append(dict(case=p,core=min(row[5] for row in t),checks=checks))
Path('results.json').write_text(json.dumps(out,indent=2)+'\n')
def brackets(series,j):
    a=[z[j+1]*math.cos(z[j]) for z in series]
    assert a[0]>0 and all(a)
    return [(i,[a[i],a[i+1]]) for i in range(len(a)-1) if a[i]*a[i+1]<0]
def flips(t,r,j):
    a,b=brackets(t,j),brackets(t,j+2)
    c,d=brackets(r,j),brackets(r,j+2)
    return [dict(numbers=[i+1,h+1],move=[x,y],rest=[v,w]) for i,(x,v) in enumerate(zip(a,c)) for h,(y,w) in enumerate(zip(b,d)) if (x[0]-y[0])*(v[0]-w[0])<0]
for row in out:
    p=tuple(row['case']);r=data[20,0,p[2],.01,1,1]
    row['brackets']=[flips(data[p],r,j) for j in [6,10,14]]
    print(p,[[w['numbers'] for w in l] for l in row['brackets']])
Path('results.json').write_text(json.dumps(out,indent=2)+'\n')
