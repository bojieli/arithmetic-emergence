from pathlib import Path
import sys,os,subprocess,tempfile
from functools import lru_cache
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from scorepanel import *
from data import *
from free import bands
from settings import sequence,table
from analyze import diagnose,library_at
path=base/'linear'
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
        while os.getloadavg()[0]>25:time.sleep(20)
        c=setup(d,L,c0['mode'],c0['velocity'],0.);h=c['h']
        data=model(td,c)
        z=out[n0]=dict()
        if model==lattice and (base/(n0+'.bin')).exists():
            active=isolate(h,decode_file(base/(n0+'.bin'),h)[0],0,not c['velocity'])
            z['pilot']=[max(abs(b-active[294][i][j])for j,b in data[294][i].items())/max(map(abs,data[294][i].values()))for i in (0,1)]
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
        for label,src in [('local',blind.parent/'local/local.cpp'),('continuum',path/'continuum.cpp')]:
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
