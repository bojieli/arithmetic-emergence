from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess,json
from launch import jobs
from volume import large
with TemporaryDirectory() as d:
    exe=d+'/spec'
    subprocess.run(['c++','-std=c++17','-O3','spectral.cpp','-o',exe],check=True)
    cases={**jobs(2),**large()}
    for k,c in cases.items():
        if c['gamma']==0:continue
        seq=[c['m'],c['n'],c['steps'],int(c['top']),int(c['axis']=='X'),0,c['amp'],c['q'],c['speed'],c['width'],*c['prev'],*[x for v in c['cell'] for x in v]]
        pred=subprocess.check_output([exe],input=' '.join(map(str,seq))+'\n',text=True)
        Path(k+'.spec').write_text(pred)
        print(k,pred.splitlines()[-1],flush=True)
