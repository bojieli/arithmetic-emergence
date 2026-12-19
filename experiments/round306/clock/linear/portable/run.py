from pathlib import Path
import sys,os,subprocess,tempfile
from functools import lru_cache
from settings import *
from detector import *
from free import bands
import time
base=path=Path.cwd()
def panel(d,L,modes):
    return {f'd{d}L{L}{m}{"n" if v<0 else "p"}{round(1000*abs(v))}g{round(1000*g)}':setup(d,L,m,v,g)for m,v,g in modes}
def batches():
    rows=[]
    def pair(d,L,a,b):
        rows.append(tuple(panel(d,L,[(*t,.032) for t in (a,b)]).items()))
    pair(4,50,('rest',0),('boost',.35))
    for d,L in ((6,36),(8,26),(4,36),(6,26)):
        pair(d,L,('rest',0),('boost',.35))
        pair(d,L,('boost',.2),('shift',.35))
        pair(d,L,('shift',.2),('boost',.275))
        pair(d,L,('boost',-.2),('shift',.275))
        pair(d,L,('shift',-.2),('boost',.125))
        pair(d,L,('boost',.425),('shift',.125))
    for d0,L0,d1,L1 in ((6,36,8,26),(4,36,6,26)):
        rows.append(tuple(next(iter(panel(d,L,[('shift',.425,.032)]).items())) for d,L in ((d0,L0),(d1,L1))))
    return rows
def groupings():
    out={}
    for row in batches():
        for n,c in row:
            out.setdefault((c['d'],c['period']),{})[n]=c
    return out
@lru_cache(maxsize=12)
def spectrum(d,L,M):
    c=setup(d,L,'rest',0.,0.);c['M']=M
    return bands(c)
def lattice(td,c):
    text=' '.join(map(str,sequence(c)))+'\n'+spectrum(c['d'],c['period'],c['M'])
    p=td/'case'
    with (td/'case.probe').open('w')as f:subprocess.run([td/'local'],input=text,text=True,stdout=f,check=True)
    return row_data(c,str(p),True)
def continuum(td,c):
    h=c['h'];R=round(4.5/h);L=c['period']
    text=' '.join(map(str,[c['M'],L,R,h,c['c2'],c['mass'],*table(L,c['M'],c['velocity'],c['mode'])]))+'\n'
    block=memoryview(subprocess.check_output([td/'continuum'],input=text.encode())).cast('d')
    assert len(block)==151*4*(2*R+1)
    def terms(t,n):
        offset=(t-270)*4*(2*R+1)+n
        return {j-R:complex(block[offset+4*j],block[offset+4*j+1])for j in range(2*R+1)}
    return {t:(terms(t,0),terms(t,2),None) for t in range(270,421)}
def same_sensor(td,cases,d,L,model):
    out={}
    for n0,c0 in cases.items():
        
        c=setup(d,L,c0['mode'],c0['velocity'],0.);h=c['h']
        data=model(td,c)
        z=out[n0]=dict()
        if not c['velocity']:
            e=estimate('complex',h,*data[294][:2])
            z['rest']=e;ref=library_at(data,h,e['x'])
            assert ref
        else:
            a=diagnose([data[t]for t in range(294,394)],ref,h)
            z['clock']=a
            print(n0,model.__name__,d,a.get('ratio'),a.get('accepted',a.get('error')),flush=True)
    return out
def run():
    with tempfile.TemporaryDirectory() as folder:
        td=Path(folder)
        for label,src in [('local',path/'local.cpp'),('continuum',path/'continuum.cpp')]:
            subprocess.run(['c++','-O3','-std=c++17',src,'-o',td/label],check=True)
        seen=set()
        for (d,L),cases0 in groupings().items():
            if L==50:continue
            if len(sys.argv)>1 and f'd{d}L{L}'not in sys.argv:continue
            for m,model in [(d,lattice),(d,continuum),(16,continuum),(32,continuum)]:
                tag=f'{model.__name__}d{m}L{L}'
                if tag in seen:continue
                seen.add(tag)
                selected={n.replace(f'd{d}L{L}',f'd{m}L{L}'):z for n,z in cases0.items()}
                z=same_sensor(td,selected,m,L,model)
                (path/(tag+'.json')).write_text(json.dumps(z,allow_nan=False,indent=1)+'\n')
if __name__=='__main__':run()
