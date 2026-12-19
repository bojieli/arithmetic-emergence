"""Offline diagnostics and CPU validation of the stored GPU runs."""
from pathlib import Path
import hashlib,math,subprocess,tempfile,sys,json
root=Path(__file__).resolve().parent
def load(file,rate=1):
    raw=(root/file).read_bytes()
    runs={}
    for line in raw.splitlines():
        vals=list(map(float,line.split()))
        if len(vals)!=(21 if file in ("mode_samples.txt","flat_samples.txt","tangent_samples.txt") else 16 if rate==1 else 18):raise ValueError(line)
        assert all(map(math.isfinite,vals))
        m,L,s,T,v,e,d=vals[:7]
        r=runs.setdefault((int(m),int(L),int(s),int(T),v,e,int(d)),[])
        assert len(r)==vals[7]
        r.append(vals[8:])
    assert all(len(r)==p[3]*rate+1 for p,r in runs.items())
    return runs,hashlib.sha256(raw).hexdigest()
def unwrap(rows,j):
    p=[0.]
    for x,y in zip(rows,rows[1:]):p.append(p[-1]+math.remainder(y[j]-x[j],math.tau))
    return p
def slope(q):
    c=(len(q)-1)/2
    return sum((j-c)*v for j,v in enumerate(q))/sum((j-c)**2 for j in range(len(q)))
def test(mov,rest,A,B,rate=1):
    rows=mov[A:B+1]
    ref=rest[A:B+1]
    vx=[rate*(y[0]-x[0]) for x,y in zip(rows,rows[1:])]
    P=sum(math.sqrt(max(0,1-x*x)) for x in vx)/(B-A)
    z=dict(start=A,end=B,v=sum(vx)/(B-A),P=P,largest_speed=max(map(abs,vx)),max_gap=max(abs(x[1]) for x in rows),drift=max(abs(x[2]/mov[0][2]-1) for x in rows))
    for x,j in [(ref,'rest'),(rows,'moving')]:
        z[j+'_core']=min(y[3] for y in x)
        if rate==5:
            z[j+'_tag_weight_ratio']=x[-1][8]/x[0][8]
            z[j+'_min_slab']=min(y[9] for y in x)
        z[j+'_tag_min']=min(y[7] for y in x)
        z[j+'_carrier_min']=min(y[5] for y in x)
    for j,name in [(4,'carrier'),(6,'tag')]:
        u,w=unwrap(rows,j),unwrap(ref,j)
        ratio=slope(u)/slope(w)
        z[name]=dict(rest=rate*slope(w),moving=rate*slope(u),ratio=ratio,rel=ratio/P-1 if P else None,
                     max_increment=max(abs(y-x) for arr in (u,w) for x,y in zip(arr,arr[1:])))
    z['differential']=z['tag']['ratio']/z['carrier']['ratio']-1
    return z
def verify(data):
    summary=[]
    with tempfile.TemporaryDirectory() as d:
        exe=Path(d)/'ref'
        subprocess.run(['c++','-O3','-std=c++17',str(root/'reference.cpp'),'-o',exe],check=True)
        for key,rows in data.items():
            m,L,s,T,v,e,div=key
            if L!=121:continue
            params=[m,v,div,e,1,1,s]
            ref=[list(map(float,x.split())) for x in subprocess.check_output([exe,*map(str,params)],text=True).splitlines()]
            err=[0.]*8
            for i,r in enumerate(ref):
                expected=[r[1],r[3]-r[1],r[4],r[5],r[6],r[7],r[8],r[9]]
                err=[max(b,abs(x-y)) for b,x,y in zip(err,expected,rows[i])]
            print('CPU',key,err)
            summary.append(dict(case=key,max_abs_diff=err))
    return summary
def onset(rows,rate=1):
    def first(col,thr):
        return next((i/rate for i,x in enumerate(rows) if x[col]<thr),None)
    return dict(core90=first(3,.90),core75=first(3,.75),core50=first(3,.50),weak=first(7,.2),alias_risk=next((i/rate for i in range(1,len(rows)) if abs(math.remainder(rows[i][6]-rows[i-1][6],math.tau))>3.),None))
def main():
    files=sys.argv[1:] or ['samples.txt','long_samples.txt']
    records={};digests={}
    for f in files:
        rows,digests[f]=load(f)
        records.update(rows)
    summary=[]
    for cfg,rows in records.items():
        m,L,s,T,v,e,d=cfg
        if not v:continue
        ref=records[m,L,s,T,0.,e,d]
        windows=[test(rows,ref,0,end) for end in (120,240,480,960,1920,3840) if end<=T]
        sliding=[test(rows,ref,t,t+120) for t in range(0,T,120)]
        summary.append(dict(case=cfg,windows=windows,blocks=sliding,onset_rest=onset(ref),onset_moving=onset(rows)))
        for z in windows:
            print(cfg,z['end'],*['%.6g'%a for a in [z['v'],z['carrier']['rel'],z['tag']['rel'],z['differential'],z['moving_core'],z['rest_core'],z['max_gap'],z['moving_tag_min']]])
    follow=[]
    if not sys.argv[1:]:
        high,digests['follow_samples.txt']=load('follow_samples.txt',5)
        for cfg,rows in high.items():
            m,L,s,T,v,e,d=cfg
            if not v:continue
            ref=high[m,L,s,T,0.,e,d]
            windows=[test(rows,ref,0,end*5,5) for end in [120,240,480,600,720,840,960]]
            decimated=test(rows[::5],ref[::5],0,T)
            follow.append(dict(case=cfg,windows=windows,decimated=decimated,onset_rest=onset(ref,5),onset_moving=onset(rows,5)))
    sectors=[]
    if not sys.argv[1:]:
        for f in ['mode_samples.txt','flat_samples.txt','tangent_samples.txt']:
            qs,digests[f]=load(f)
            for cfg,rows in qs.items():
                spectral=[]
                for t in (0,120,240,360,480,600,720,840,960,1080,1200):
                    z=rows[t]
                    spectral.append(dict(t=t,first_growth=z[10]/rows[0][10],second_share=z[11]/(z[10]+z[11]),contrast=(z[10]+z[11])/z[12],
                       core=z[3],slab=z[9],norm=z[8]))
                err=max(abs(z[10]+z[11]-z[8])/z[12] for z in rows)
                assert err<1e-11
                sectors.append(dict(source=f,case=cfg,spectral=spectral,max_parseval_error=err))
    cpu=verify(records)
    assert max(max(x['max_abs_diff']) for x in cpu)<1e-6
    (root/'results.json').write_text(json.dumps(dict(files=digests,cpu=cpu,summary=summary,fast=follow,sectors=sectors),indent=2,allow_nan=False)+'\n')
if __name__=='__main__':main()
