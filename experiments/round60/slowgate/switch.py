"""Synchronized nearest-hopping attenuation. Separate resource control."""
from pathlib import Path
import work
import hashlib,json,math,sys
from gpu import launch,cell,root
from run import decode,load,center_error
def configs():
    for axis,mode in ((0,31),(3,31),(0,32)):
        trials=[(1,b) for b in range(-2,3)]
        if axis==0:trials.extend([(-2,-2),(-2,0)])
        for a,b in trials:yield axis,a,b,mode,*cell()
def source():
    s=(root/'wave.cu').read_text()
    s=s.replace('int frames=1;', 'm.K=active&&offset<10?(rate==31?0.:.0025):.25;\n       int frames=1;')
    assert 'm.K=active' in s
    return s
def analyze():
    D=load('switch.txt')
    assert set(D)=={cfg[:4] for cfg in configs()}
    rows=[]
    costs={}
    for line in Path('work.txt').read_text().splitlines():
        vals=list(map(float,line.split()))
        costs[tuple(vals[:4])]=vals[4:]
    for (axis,a,b,mode),R in D.items():
        r=R[-1]
        c=[r[i]/math.sqrt(r[7]*r[8]) for i in (9,10,11,12)]
        pred=decode(c,-1);label=a*b%5
        dot=r[[9,11,31,32,12][-label%5]]
        error=math.sqrt(max(0.,(r[7]+r[8]-2*dot)/r[7]))
        ref=center_error(R,axis,17);sig=center_error(R,axis,23)
        fraction=min(r[7]/r[5],r[8]/r[6]);retention=min(r[7]/R[0][5],r[8]/R[0][6])
        if mode==31:assert error<1e-5 and r[16]<1e-20
        ok=pred['temporal']==label and max(ref,sig)<=2.1 and error<.1 and fraction>.5 and retention>.25
        Hstart,net,absolute=costs[axis,a,b,mode]
        rows.append(dict(net_work_fraction=net/Hstart,absolute_work_fraction=absolute/Hstart,axis=axis,mode=mode,a=a,b=b,label=label,prediction=pred,shape_error=error,pilot_error=ref,
                         signal_error=sig,min_fraction=fraction,min_retention=retention,channels=c,success=ok))
        print(axis,mode,a,b,label,pred['temporal'],pred['pilot'],'%.3g %.4g %.4g %.4g'%(error,sig,fraction,retention),ok)
    Path('switch.json').write_text(json.dumps(rows,indent=1,allow_nan=False)+'\n')
if __name__=='__main__':
    assert hashlib.sha256(Path('switch.md').read_bytes()).hexdigest()==Path('switch.sha256').read_text().split()[0]
    if '--launch' in sys.argv:
        launch('combined.txt',configs(),work.inject(source()))
        work.split(root)
    analyze()
