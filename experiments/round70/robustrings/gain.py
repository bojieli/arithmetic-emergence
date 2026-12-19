"""Independent envelope predictions versus measured pilot tag power on X."""
import json,math
from pathlib import Path
if __name__=='__main__':
    approx=json.loads(Path('hill.json').read_text())[-1]
    measured={g['kappa']:g['trials'][0]['ref_tag_gain'] for g in json.loads(Path('results.json').read_text()) if g['axis']==0 and g['setting']=='frozen'}
    out=[]
    print('κ | Half-period trace | Predicted | Measured | Absolute relative error')
    print('---|---:|---:|---:|---:')
    for row in approx['rows']:
        k=row['kappa']
        if k not in measured:continue
        p=row['power'];g=measured[k];relative=abs(p/g-1)
        out.append(dict(kappa=k,predicted=p,observed=g,relative=relative))
        print('%.7g | %.8f | %.5g | %.5g | %.3f%%'%(k,row['trace'],p,g,100*relative))
    assert len(out)==8
    Path('gain.json').write_text(json.dumps(out,indent=1)+'\n')
