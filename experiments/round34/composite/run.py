from pathlib import Path
from math import sqrt,pi,log2
import subprocess,tempfile,os,json
root=Path(__file__).resolve().parent
params=[]
for U in (16,32,64,128,256):
    L={16:11,32:8,64:7,128:6,256:5}[U]
    for e in [0.,.5]:
        for r in range(7):
            params.append((L,U,r,e))
    params.extend([(L,U,-1,.5)]+[(L,U,r,1.) for r in range(7)])
params.extend([(14,16,1,.5),(11,32,1,.5)])
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'bound'
    subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',root/'bound.cpp','-o',exe],check=True)
    text=''.join(f'{L} {U} {r} {e} {h}\n' for L,U,r,e in params for h in [.04,.02,.01])
    records=iter(subprocess.check_output([exe],input=text,text=True).splitlines())
rows=[]
for L,U,r,e in params:
    a,b,c=([float(x) for x in next(records).split()] for _ in range(3))
    def extrap(l,r):return [(4*y-x)/3 for x,y in zip(l,r)]
    coarse=extrap(a,b);fine=extrap(b,c)
    err=max(abs(x-y) for x,y in zip(coarse[1:5],fine[1:5]))
    z,x,y,w,berry,_,yx,wx,p0,_=fine
    dim=3 if e<1 else 0
    if e==1:assert max(abs(x),abs(y),abs(w))<1e-9
    else:assert min(x,y,w)>0
    oblique=[2*t[-1]/(h*h*(.36*x+.64*y+w))-1 for t,h in zip((a,b,c),(.04,.02,.01))] if dim else []
    rows.append(dict(oblique=oblique,L=L,U=U,r=r,e=e,shift=z,x=x,y=y,w=w,berry=berry,err=err,
                     res=max(t[5] for t in (a,b,c)),off=max(abs(yx),abs(wx)),p0=p0,
                     anisotropy=abs(x/w-1) if dim else None,
                     dos=(2**1.5/(6*pi*pi*sqrt(x*y*w))) if dim else None))
print('checks',max(s['err'] for s in rows),max(s['res'] for s in rows),max(s['off'] for s in rows),max(abs(s['x']-s['y']) for s in rows))
def get(U,r,e):
    return next(a for a in rows if a['U']==U and a['r']==r and a['e']==e)
summary=[]
for U in (16,32,64,128,256):
    for e in (0,.5):
        a=get(U,1,e)
        z=get(U,0,e)
        levels=sorted(get(U,r,e)['shift'] for r in range(7))
        delta=min(y-x for x,y in zip(levels,levels[1:]))
        result=dict(U=U,e=e,x=a['x'],w=a['w'],anisotropy=a['anisotropy'],berry=a['berry'],
                    split=z['shift']-a['shift'],minimum_unsigned_gap=delta,leading=4*(1-e*e)/U,
                    ratio=delta/a['w'],dos=a['dos'])
        print(result,flush=True)
        summary.append(result)
for high in rows[-2:]:
    ref=get(high['U'],high['r'],high['e'])
    print('box',high['U'],max(abs(ref[name]-high[name]) for name in ('x','y','w','berry','shift')))
assert max(abs(get(U,r,e)['shift']-get(U,r,0)['shift']) for U in (16,32,64,128,256) for r in range(7) for e in [.5,1.])<1e-11
assert max(abs(get(U,1,.5)['berry']+get(U,-1,.5)['berry']) for U in (16,32,64,128,256))<1e-11
print('worst oblique', [max(abs(x['oblique'][j]) for x in rows if x['e']<1) for j in range(3)])
print('min',min(min(x['x'],x['y'],x['w']) for x in rows if x['e']<1))
Path(__file__).with_name('results.json').write_text(json.dumps(dict(rows=rows,summary=summary),indent=2)+'\n')
