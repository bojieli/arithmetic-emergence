"""Reconstruct localization profiles, raw data checks and finite-box differences."""
from pathlib import Path
import hashlib,math,json
from launch import jobs,suite
def quant(z,p):
    s=0.
    for i,w in enumerate(z):
        s+=w
        if s>=p:
            assert i<200
            return (i+1)/10
    raise ValueError((s,p))
def profile(a,ref):
    assert len(a)==408
    w,r,t,z,edge,core=a[:6]
    assert w>0 and abs((t+z)/r-1)<1e-9
    out=dict(weight=w,rms=math.sqrt(r/w),transverse_rms=math.sqrt(t/w),longitudinal_rms=math.sqrt(z/w),edge=edge/w,core=core/w,core_initial=core/ref[0])
    for key,i in [('sphere',6),('cylinder',207)]:
        y=[q/w for q in a[i:i+201]]
        y0=[q/ref[0] for q in ref[i:i+201]]
        assert abs(sum(y)-1)<1e-9 and abs(sum(y0)-1)<1e-9 and min(y)>=0
        out[key]=dict(r50=quant(y,.5),r90=quant(y,.9),overlap=sum(math.sqrt(a*b) for a,b in zip(y,y0)))
    assert abs(sum(a[6:56])/w-core/w)<1e-7
    return out
def parse(file):
    data={}
    for line in Path(file).read_text().splitlines():
        m,h,n,d,H,t,X,W,*a=map(float,line.split())
        assert len(a)==816 and all(map(math.isfinite,a))
        r=data.setdefault(int(d),[])
        assert t==len(r)*12
        r.append((X,W,a))
    return data
def analyze(stage):
    data=parse(stage+'.txt')
    rows=[]
    for m,h,n,d,H in jobs(stage):
        r=data[d]
        assert len(r)==11
        dx,dw=((0,1),(1,0),(2**-.5,2**-.5))[d]
        speed=((r[-1][0]-r[0][0])*dx+(r[-1][1]-r[0][1])*dw)/120
        row=dict(d=d,H=H,shape=[m,h,n],sites=m*h*n*5,half_width=h*H/10,speed=speed)
        samples=[]
        for k,(X,W,y) in enumerate(r):
            samples.append(dict(t=12*k,X=X,W=W,energy=profile(y[:408],r[0][2][:408]),contrast=profile(y[408:],r[0][2][408:])))
        row['samples']=samples
        for key in ('energy','contrast'):
            init=samples[0][key]
            z=[r[key] for r in samples[5:]]
            w=dict(initial_r90=init['sphere']['r90'],maximum_r90=max(q['sphere']['r90'] for q in z),
                   maximum_transverse_r90=max(q['cylinder']['r90'] for q in z),maximum_transverse_ratio=max(q['transverse_rms']/init['transverse_rms'] for q in z),
                   min_overlap=min(q['sphere']['overlap'] for q in z),max_edge=max(q['edge'] for q in z),min_core=min(q['core'] for q in z),min_local_initial=min(q['core_initial'] for q in z))
            w['passed']=w['maximum_r90']<=1.5*w['initial_r90'] and w['maximum_r90']<row['half_width'] and w['maximum_transverse_ratio']<=1.5 and w['min_overlap']>=.9 and w['max_edge']<.01 and (key!='contrast' or w['min_local_initial']>=.25)
            row[key]=w
        row['passed']=row['energy']['passed'] and row['contrast']['passed'] and speed>=.75*.35
        rows.append(row)
        print(stage,d,row['passed'],round(speed,5),*[tuple(round(row[key][q],6) for q in ('initial_r90','maximum_r90','maximum_transverse_ratio','min_overlap','max_edge','min_core')) for key in ('energy','contrast')])
    return rows
def check_ref(rows):
    prior={}
    for line in Path('../../round52/mobile/primary.txt').read_text().splitlines():
        m,h,n,g,d,v,e,t,*a=map(float,line.split())
        if g==0 and v and t%12==0:prior[d,e,t]=a
    err=[0.,0.,0.,0.]
    for row in rows:
        for q in row['samples']:
            p,m=[prior[row['d'],e,q['t']] for e in (.004,-.004)]
            for i,z in enumerate((q['X']-(p[0]+m[0])/2,q['W']-(p[1]+m[1])/2,q['contrast']['core']-p[13]/p[11],q['energy']['weight']/((p[2]+m[2])/2)-1)):
                err[i]=max(err[i],abs(z))
    print('check',err)
    assert max(err)<1e-6
    return dict(zip(('X','W','contrast_core','energy_relative'),err))
def difference(a,b):
    out=[]
    for r,q in zip(a,b):
        assert r['d']==q['d']
        pairs=list(zip(r['samples'],q['samples']))
        d=dict(axis=r['d'],center=max(math.hypot(x['X']-y['X'],x['W']-y['W']) for x,y in pairs))
        for key in ('energy','contrast'):
            z=[(x[key],y[key]) for x,y in pairs]
            p={k:max(abs(x[k]-y[k]) for x,y in z) for k in ('core','transverse_rms','longitudinal_rms','rms','edge')}
            for k in ('sphere','cylinder'):
                for t in ('r50','r90'):p[k+'_'+t]=max(abs(x[k][t]-y[k][t]) for x,y in z)
            p['sensitivity']=p['core']>.01 or max(p['sphere_r90'],p['cylinder_r90'])>.200000001
            d[key]=p
        out.append(d)
    return out
if __name__=='__main__':
    out={'sha256':{},'differences':{}}
    for stage in suite:
        path=Path(stage+'.txt')
        if path.exists():
            out['sha256'][stage]=hashlib.sha256(path.read_bytes()).hexdigest()
            out[stage]=analyze(stage)
    out['reference_check']=check_ref(out['reference'])
    for a,b in [('reference','coarse'),('coarse','wide'),('fine','finewide'),('coarse','middle'),('middle','fine'),('coarse','fine')]:
        if a in out and b in out:out['differences'][a+'_'+b]=difference(out[a],out[b])
    Path('results.json').write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
