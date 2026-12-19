import sys,subprocess,time
from pathlib import Path
sys.path.insert(0,str(Path('..').resolve()))
from design import *
from free import bands
from tempfile import TemporaryDirectory
from ball import basis,calculate
def name(d,k,pos):
    if not pos and d in (2,8):return f'../h{9 if d==2 else 11}k{round(k*1000)}g0'
    return f'd{d}k{round(k*1000)}p{int(pos)}'
def cfg(d,k):
    return config(d,120,k,0.,24,32 if d in (2,8) else .8/d,True,.8/d)
if __name__=='__main__':
    subprocess.run([sys.executable,"build.py"],check=True)
    with TemporaryDirectory() as td:
        for stem in ('plus','sphere','free'):
            subprocess.run(['c++','-O3','-std=c++17',('../' if stem=='free' else '')+stem+'.cpp','-o',td+'/'+stem],check=True)
        for d in (2,8,16,32,64,128):
            start=time.monotonic()
            B=bands(cfg(d,0))
            if d in (2,8):G=basis(cfg(d,0))
            for k in ((0.,.125,.1,.15,.2) if d in (2,8) else (0.,.125)):
                c=cfg(d,k)
                for pos in ((True,) if d in (2,8) else (True,False)):
                    label=name(d,k,pos)
                    text=' '.join(map(str,sequence(c)))+'\n'+B
                    rows=subprocess.check_output([td+('/plus' if pos else '/free')],input=text,text=True)
                    Path(label+'.spec').write_text(rows)
                    print(label,round(time.monotonic()-start,3),flush=True)
                    if d in (2,8):
                        data=calculate(td+'/sphere',label,c,G)
                        Path(label+'.ball').write_text(json.dumps(data,indent=1)+'\n')
                        print(data['projected'],flush=True)
