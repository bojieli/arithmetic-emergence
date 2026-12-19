from launch import jobs
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess,json
with TemporaryDirectory() as d:
    exe=d+'/check'
    subprocess.run(['c++','-std=c++17','-O3','check.cpp','-o',exe],check=True)
    out={}
    for name,c in jobs(0).items():
        seq=[c['m'],c['n'],c['steps'],int(c['top']),int(c['axis']=='X'),c['gamma'],c['amp'],c['q'],c['speed'],c['width'],*c['prev'],*[x for v in c['cell'] for x in v]]
        pred=subprocess.check_output([exe],input=' '.join(map(str,seq))+'\n',text=True)
        obs=[list(map(float,row.split()[1:])) for row in Path(name+'.txt').read_text().splitlines() if row.startswith('D ')]
        steps=[list(map(float,row.split())) for row in pred.splitlines()]
        assert len(obs)==len(steps)
        err=[]
        for r,v in zip(steps,obs):
            assert r[0]==v[0]
            actual=[v[i+8] for i in (0,2,4,5,10,11,12,13,14,15)]
            err.append([abs(x-y)/max(1,abs(x)) for x,y in zip(r[1:],actual)])
        out[name]=dict(samples=len(obs),max_error=max(map(max,err)),by_column=list(map(max,zip(*err))))
        print(name,out[name],flush=True)
        assert out[name]['max_error']<1e-8
    Path('check.json').write_text(json.dumps(out,indent=1)+'\n')
