from send import *
from free import bands
from ball import basis
from observer import read
from tempfile import TemporaryDirectory
from functools import lru_cache
def small(d):
    return {f'd{d}L60{mode}p{round(v*1000)}g{round(g*1000)}':setup(d,60,mode,v,g)
        for g in ((0.,.032)if d==4 else (0.,))for v in (0.,.20,.35)for mode in (('boost','shift')if v else ('rest',))}
@lru_cache(maxsize=6)
def common(d,M):
    c=config(d,60,0.,0.,M)
    return bands(c),basis(c)
def spectral():
    with TemporaryDirectory()as td:
        for k in ('free','sphere','local'):
            subprocess.run(['c++','-std=c++17','-O3',('' if k=='local'else '../')+k+'.cpp','-o',td+'/'+k],check=True)
        for d in (2,4,8):
            for name,c in small(d).items():
                if c['gamma']:continue
                B,G=common(d,c['M']);seq=lambda v:' '.join(map(str,sequence(v)))+'\n'
                for k,ext in [('free','.spec'),('local','.probe')]:
                    p=Path(name+ext)
                    if not p.exists():p.write_text(subprocess.check_output([td+'/'+k],input=seq(c)+B,text=True))
                data=read(c,name,True)[0]
                p=Path(name+'.ball');y={}
                if not p.exists() and d==4:
                    for tick in [294,303,343,384,393]:
                        paths=('nominal','axis','charge','intensity','projected')
                        loc=' '.join(str(data[tick]['paths'][p]['x'])for p in paths)
                        raw=seq(dict(c,steps=tick*2))+loc+'\n'+G
                        rows=subprocess.check_output([td+'/sphere'],input=raw,text=True).splitlines()
                        y[tick]={p:dict(zip(('center','intensity','charge','momentum','negative'),map(float,row.split())))for p,row in zip(paths,rows[1:])}
                    p.write_text(json.dumps(y,indent=1)+'\n')
                print(name,flush=True)
if __name__=='__main__':spectral()
