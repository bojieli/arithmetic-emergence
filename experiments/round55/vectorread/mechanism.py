from pathlib import Path
import sys,hashlib,json,math
from gpu import cell,launch
from run import load,channel,decode,distance
def configs():
    for b in range(-2,3):yield 0,1,b,1,*cell()
    yield 0,-2,-2,1,*cell()
def stats(mode,generate):
    src=Path('wave.cu').read_text()
    if mode=='zero':
        src=src.replace('m.K=.25;','m.K=0;').replace('1.3+m.K*lambda','1.3+.25*lambda')
    else:
        src=src.replace('t==50+5*gap*i','t==50+gap*i')
    assert src!=Path('wave.cu').read_text()
    target=mode+'.txt'
    if generate:launch(target,configs(),src)
    data=load(target)
    assert set(data)=={cfg[:4] for cfg in configs()}
    out=[]
    for (axis,a,b,_),R in data.items():
        r=R[-1]
        c=channel(r);pred=decode(*c)
        if mode=='zero':
            assert all(z[16]<1e-20 and abs(z[6]/z[5]-1)<1e-10 for z in R if z[4]>=21)
        out.append(dict(a=a,b=b,label=a*b%5,c=c,pred=pred,mean_difference=r[16],signal_tag_ratio=r[6]/r[5],
                        pilot_error=distance(R,axis,17),signal_error=distance(R,axis,23)))
        print(mode,a,b,a*b%5,pred['temporal'],pred['oriented'],round(c[0],4),round(c[1],4))
    return out
if __name__=='__main__':
    assert hashlib.sha256(Path('mechanism.md').read_bytes()).hexdigest()==Path('mechanism.sha256').read_text().split()[0]
    results={mode:stats(mode,'--launch' in sys.argv) for mode in ('zero','one_step')}
    Path('mechanism.json').write_text(json.dumps(results,indent=1,allow_nan=False)+'\n')
