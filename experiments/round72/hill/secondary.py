from gpu import launch,weights,cell
from run import load,assess
from pathlib import Path
import sys,json
def cases():
    for i,v,e in ((6,0.,.00004),(0,.35,.004)):
        for dt in (.1,.05):
            yield i,weights[i],v,e,dt,*cell()
if __name__=='__main__':
    if '--gpu' in sys.argv:launch('secondary.txt',cases())
    D=load('samples.txt');F=load('secondary.txt')
    assert set(F)=={(v,e,dt,i) for i,k,v,e,dt,*r in cases()}
    out=[]
    for i,v,e in ((6,0.,.00004),(0,.35,.004)):
        for dt in (.2,.1,.05):
            key=(v,e,dt,i);T=(D if dt==.2 else F)[key]
            assert T[0][5:]==D[v,e,.2,i][0][5:]
            g=assess(key,T)
            out.append({k:g[k] for k in ('k','eps','v','dt','drift','G60','G120','leak120')})
            print(out[-1])
    Path('secondary.json').write_text(json.dumps(out,indent=1)+'\n')
