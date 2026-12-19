import os,math as m,subprocess,json,tempfile,bisect
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
K=.20890894205034952
eta=1+.04*(.2*m.log(84.79318771573914)-.8)
def speed(d):return (1+1/eta)/2*m.sqrt((1+eta**2)/2*(1+K-.96*K/d**2))
def phase(v):
    z=[0.]
    for x,y in zip(v,v[1:]):z.append(z[-1]-m.remainder(y-x,m.tau))
    return z
def acquire(args):
    job,p=args
    cmd=[exe,*map(str,[job[k] for k in ('d','box','R','shape','amp','gamma')]+p)]
    lines=subprocess.check_output(cmd,text=True).splitlines()
    rows=[list(map(float,z.split())) for z in lines]
    assert len(rows)==241*3
    data=list(zip(*rows[::3]))
    charge=[]
    for k in [2,6]:
        Q=data[k];charge.append(dict(Q0=Q[0],fraction=max(abs(q/Q[0]-1) for q in Q),
        negative=max(data[k+2]),flux=max(map(abs,data[k+3])),centers=data[k+1]))
    return dict(old=data[0],center=data[1],charge=charge,angles=[phase([ln[-3] for ln in rows[k::3]])for k in [1,2]])
def metrics(job,r,mv,ref):
    c=speed(job['d'])
    assert max(abs(x-y) for x,y in zip(mv['old'],ref[3]))<1e-9
    def segment(k,key):
        xx=mv[key][::k]
        v=[(b-a)/(.2*k*c) for a,b in zip(xx,xx[1:])]
        out=dict(spacing=k*.2,low=min(v),high=max(v),invalid=sum(abs(x)>=1 for x in v))
        if out['invalid'] or key=='old':return out
        tau=[0.]
        for b in v:tau.append(tau[-1]+.2*k*m.sqrt(1-b*b))
        out.update(tau=tau[-1],clock=[])
        for s,h in zip(r['angles'],mv['angles']):
            assert all(y>x for x,y in zip(s,s[1:])) and min(h)>=0 and max(h)<s[-1]
            def age(q):
                i=max(1,bisect.bisect_left(s,q))
                return .2*(i-1+(q-s[i-1])/(s[i]-s[i-1]))
            def err(z):return max(abs(a-b)for a,b in zip(z[::k],tau))/tau[-1]
            out['clock'].append(dict(linear=err([q*48/s[-1]for q in h]),equal=err([age(q) for q in h]),age=age(h[-1])))
        out['passed']=all(max(a['linear'],a['equal'])<.01 for a in out['clock'])
        return out
    result=dict(job=job,rest=r,move=mv)
    for key in ('old','center'):result[key]=[segment(k,key) for k in [1,5,10,20,40]]
    assert result['old'][0]['invalid']==ref[4][0][2]
    return result
if __name__=='__main__':
    jobs=json.load(open('inputs.json'))
    ref=json.load(open('reference.json'))
    with tempfile.TemporaryDirectory()as tmp:
        exe=Path(tmp)/'wave'
        subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17','wave.cpp','-o',exe],check=True)
        with ThreadPoolExecutor(3) as pool:
            pending=[(pool.submit(acquire,(j,[0,0])),pool.submit(acquire,(j,j['p']))) for j in jobs]
            res=[]
            for j,(a,b),old in zip(jobs,pending,ref):
                t=metrics(j,a.result(),b.result(),old)
                s=t['center'][0]
                print(*(j[k] for k in ['d','amp','gamma']),t['old'][0]['invalid'],*[round(s[k],7) for k in ['low','high','tau']],*[tuple(round(u,7)for u in z.values()) for z in s['clock']],s['passed'],flush=True)
                res.append(t)
    for key in ('fraction','negative','flux'):print(key,max(t[key]for z in res for d in ['move','rest']for t in z[d]['charge']))
    json.dump(res,open('results.json','w'),indent=1)
