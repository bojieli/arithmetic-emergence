"""Uniform observer responses in a periodic 5-residue field."""
from pathlib import Path
import json,tempfile,subprocess
from concurrent.futures import ThreadPoolExecutor
home=Path(__file__).resolve().parent
def trial(c):
    cfg=[c[0],61,*c[1:],118,8,.25,180]
    raw=subprocess.check_output([exe],input=' '.join(map(str,cfg))+'\n',text=True)
    rows=[];core=None
    for line in raw.splitlines():
        r=line.split()
        if r[0]=='core':core=list(map(float,r[1:]))
        else:rows.append(list(map(float,r)))
    def formula(i):return 3*1.72*.25*.04**2+sum(.04**(2-j)*rows[j][i] for j in range(3))
    assert abs(rows[2][2]-.25*.04**2)<2.e-15 and abs(rows[3][2]-formula(4))<2.e-15
    result=dict(config=cfg,tag=core,first=rows[2][2],second=rows[3][2],prediction=formula(4),uniform_prediction=formula(5),excess=rows[3][2]-formula(5),trace=[t[:3] for t in rows])
    return result
if __name__=='__main__':
    cases={'area':(1,1,0,0,.01),'shift':(1,1,3,0,.01),'reverse_matched':(-1,4,0,0,.01),'double_matched':(2,3,0,0,.01),
           'scramble':(2,3,1,1,.01),'reverse_fixed':(-1,1,0,0,.01),'double_fixed':(2,1,0,0,.01),
           'carry':(0,1,0,0,.01),'square':(9,1,0,0,.01),'untagged':(1,1,0,0,0.),'untagged_carry':(0,1,0,0,0.),
           'small':(1,1,0,0,.005),'tiny':(1,1,0,0,.0025)}
    configs={name:[20,*cfg] for name,cfg in cases.items()}
    for name in ['area','carry','untagged']:
        configs['large_'+name]=[30,*cases[name]]
    with tempfile.TemporaryDirectory() as td, ThreadPoolExecutor(max_workers=5) as pool:
        exe=str(Path(td)/'sim')
        subprocess.run(['c++','-std=c++17','-O3',str(home/'scatter.cpp'),'-o',exe],check=True)
        runs=dict(zip(configs,pool.map(trial,configs.values())))
    for name,r in runs.items():
        key=('large_' if name.startswith('large_') else '')+'area'
        for j,ref in enumerate([key,key.replace('area','untagged')]):
            a=[abs(y[2]-x[2]) for y,x in zip(r['trace'],runs[ref]['trace'])]
            r['area_diff' if not j else 'scalar_diff']=max(a)
        print(name,r['tag'],r['excess'],r['area_diff'],r['scalar_diff'])
    assert max(runs[k]['area_diff'] for k in ['shift','scramble','double_matched','reverse_matched'])<1.e-12
    assert runs['untagged_carry']['scalar_diff']<1.e-12
    (home/'results.json').write_text(json.dumps(runs,indent=1)+'\n')
